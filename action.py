from playwright.sync_api import sync_playwright
from datetime import datetime, timedelta
from locators import LoginPageLocators, MeetingPageLocators
from test_data import LoginData, MeetingData, VideoData


def login(page):
    page.goto(LoginData.BASE_URL)
    page.locator(LoginPageLocators.EMAIL_INPUT).fill(LoginData.EMAIL)
    page.locator(LoginPageLocators.PASSWORD_INPUT).fill(LoginData.PASSWORD)
    page.locator(LoginPageLocators.SIGNIN_BUTTON).click()
    page.wait_for_load_state("load")

def create_meeting(page):
    page.locator(MeetingPageLocators.SCHEDULE_BUTTON).last.click()
    topic = page.locator(MeetingPageLocators.TOPIC_INPUT)
    topic.fill(MeetingData.TOPIC)
    meeting_name = topic.input_value() 
      
    description = page.locator(MeetingPageLocators.DESCRIPTION_TEXTAREA)
    description.fill(MeetingData.DESCRIPTION)
    
    date = page.locator(MeetingPageLocators.DATE_INPUT)
    date.click()
    page.keyboard.press("Control+A")
    date.fill(MeetingData.DATE)
    page.keyboard.press("Enter")
    meeting_date = date.input_value()
    
    page.locator(MeetingPageLocators.START_TIME_DROPDOWN).click()
    page.locator(MeetingPageLocators.START_TIME_OPTION.format(time=MeetingData.START_TIME)).click()
    start_time = page.locator(MeetingPageLocators.START_TIME_DROPDOWN).text_content().strip()
    
    page.locator(MeetingPageLocators.DURATION_HOUR_DROPDOWN).click()
    page.locator(MeetingPageLocators.DURATION_HOUR_OPTION.format(hours=MeetingData.DURATION_HOURS)).click()
    hour=page.locator(MeetingPageLocators.DURATION_HOUR_DROPDOWN).text_content().strip()
    
    page.locator(MeetingPageLocators.DURATION_MINUTE_DROPDOWN).click()
    page.locator(MeetingPageLocators.DURATION_MINUTE_OPTION.format(minutes=MeetingData.DURATION_MINUTES)).click()
    minute = page.locator(MeetingPageLocators.DURATION_MINUTE_DROPDOWN).text_content().strip()
    
    checkbox_box = page.locator(MeetingPageLocators.CHECKBOX)
    checkbox_box.click(force=True)

    page.wait_for_load_state("load")
    page.locator(MeetingPageLocators.CREATE_BUTTON).click()
    page.wait_for_load_state("load")
    return meeting_name, meeting_date, start_time, hour, minute
def prepare_join(page, name_user, name_button):
    page.wait_for_load_state()
    page.locator(MeetingPageLocators.USERNAME_INPUT).fill(name_user)
    # page.locator("label", has_text="Camera").click()
    # page.locator("label", has_text="Microphone").click()
    page.locator(MeetingPageLocators.JOIN_BUTTON.format(button_text= name_button)).click()


def format_date(date_str):
    date_obj = datetime.strptime(date_str, "%m/%d/%Y") 
    return date_obj.strftime("%b").strip() + f" {date_obj.day}, {date_obj.year}"

def get_link(page):
    meeting_name, meeting_date, start_time, hour, minute = create_meeting(page)
    formatted_date = format_date(meeting_date)
    today_date = datetime.now().strftime("%m/%d/%y")
    meeting_time = calculate_end_time(start_time, int(hour.split()[0]), int(minute.split()[0]))
    meeting_date = datetime.strptime(meeting_date, "%m/%d/%Y").date()
    today_date = datetime.strptime(today_date, "%m/%d/%y").date()
    if meeting_date == today_date:
        locator = page.locator(
            MeetingPageLocators.MEETING_LINK.format(date="Today",time=meeting_time,name=meeting_name)
        )
    else:
        locator = page.locator(
            MeetingPageLocators.MEETING_LINK.format(date=formatted_date,time=meeting_time,name=meeting_name)
        )    
    locator.wait_for(timeout=5000)
    link = locator.text_content().strip()
    return link
def delete_meeting(page,link):
    page.locator(MeetingPageLocators.LINK_ROW.format(link=link)).hover()
    page.locator(MeetingPageLocators.LINK_DELETE_BUTTON.format(link=link)).click()
    page.locator(MeetingPageLocators.CONFIRM_DELETE_BUTTON).click()
def calculate_end_time(start_time_str, duration_hours, duration_minutes):
    start_time = datetime.strptime(start_time_str, "%I:%M %p")
    duration = timedelta(hours=duration_hours, minutes=duration_minutes)
    end_time = start_time + duration
    time_format = '%#I:%M %p'

    return f"{start_time.strftime(time_format)} - {end_time.strftime(time_format)}"
def hover_meeting_toolbox(page):
    iframe = page.query_selector(MeetingPageLocators.MEETING_IFRAME)
    frame = iframe.content_frame()
    frame.locator(MeetingPageLocators.LAYOUT_WRAPPER).hover()
    return frame 
def click_end_meeting(page):
    frame = hover_meeting_toolbox(page) 
    frame.locator(MeetingPageLocators.CONTEXT_MENU_BUTTON).click()
    frame.locator(MeetingPageLocators.END_MEETING_BUTTON).click()

def init_meeting(page, context):
    link = get_link(page)
    page.locator(MeetingPageLocators.LINK_ROW.format(link=link)).hover()
    with context.expect_page() as new_page_info:
        page.locator(MeetingPageLocators.BUTTON_START.format(link=link)).click()
    new_pageHost = new_page_info.value
    new_pageHost.wait_for_load_state()
    prepare_join(new_pageHost, "Host", "Start")
    browser = context.browser
    incognito_context = browser.new_context(
        no_viewport=True,
        permissions=["camera", "microphone"]
    )
    new_pageUser1 = open_new_tab(incognito_context, link, "User1", "Join")
    new_pageUser1.wait_for_timeout(8000)
    return new_pageHost, new_pageUser1, link

def cleanup_meeting(page, host_page, link):
    host_page.bring_to_front()
    host_page.wait_for_load_state("load")
    click_end_meeting(host_page)
    page.bring_to_front()
    delete_meeting(page,link)
    
def start_meeting(page, context):
    host_page, user1_page, link = init_meeting(page, context)
    cleanup_meeting(page, host_page, link)
    
def open_new_tab(context, link, username, button_text):
    page = context.new_page()
    page.goto(link)
    prepare_join(page, username, button_text)
    return page
def wait_for_user(page,context):
    link = get_link(page)
    browser = context.browser
    incognito_context = browser.new_context(
        no_viewport=True,
        permissions=["camera", "microphone"]
    )
    page1 = open_new_tab(incognito_context, link, "User1", "Join")
    page2 = open_new_tab(incognito_context, link, "User2", "Join")
    page.bring_to_front()
    page.locator(MeetingPageLocators.LINK_ROW.format(link=link)).hover()
    with context.expect_page() as new_page_info:
        page.locator(MeetingPageLocators.BUTTON_START.format(link=link)).click()
    new_pageHost = new_page_info.value
    new_pageHost.wait_for_load_state()
    prepare_join(new_pageHost, "Host", "Start")
    page1.bring_to_front()
    page1.wait_for_timeout(20000)
    page2.bring_to_front()
    page2.wait_for_load_state("load")
    new_pageHost.bring_to_front()
    click_end_meeting(new_pageHost)
    new_pageHost.wait_for_timeout(1000)
    page.bring_to_front()
    delete_meeting(page,link)

def is_share_video_modal_visible(page) -> bool:
    target_frame = page.frames[1] 
    locator = target_frame.locator(MeetingPageLocators.SHARE_VIDEO_DIALOG)
    return locator.is_visible()

def handle_video_share_modal(page,host_page, confirm=True):
    frame = hover_meeting_toolbox(host_page)
    frame.locator(MeetingPageLocators.SHARE_VIDEO_BUTTON).click()

    if is_share_video_modal_visible(host_page):
        target_frame = host_page.frames[1]  # Frame chứa input
        input_locator = target_frame.locator(MeetingPageLocators.INPUT_VIDEO)
        input_locator.wait_for(state="visible", timeout=5000)
        input_locator.fill(VideoData.VIDEO_URL)

        if confirm:
            target_frame.locator(MeetingPageLocators.SHARE_BUTTON).click()
        else:
            target_frame.locator(MeetingPageLocators.CANCEL_BUTTON).click()
            modal_locator = target_frame.locator(MeetingPageLocators.SHARE_VIDEO_DIALOG)
            modal_locator.wait_for(state="hidden", timeout=5000)
    return frame
def share_video(page, context):
    host_page, user1_page, link = init_meeting(page, context)
    host_page.bring_to_front()
    frame = handle_video_share_modal(page,host_page, confirm=True)
    frame.locator(MeetingPageLocators.CONTEXT_MENU_BUTTON).click()
    click_end_meeting(host_page)
    page.bring_to_front()
    delete_meeting(page,link)

def stop_share_video(page, context):
    host_page, user1_page, link = init_meeting(page, context)
    host_page.bring_to_front()
    frame = handle_video_share_modal(page, host_page, confirm=False)
    click_end_meeting(host_page)
    page.bring_to_front()
    delete_meeting(page,link)

    
        

   