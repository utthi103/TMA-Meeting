
import pytest
from playwright.sync_api import sync_playwright
from action import login, create_meeting, start_meeting, wait_for_user,  share_video, stop_share_video
from screeninfo import get_monitors
from locators import LoginPageLocators, MeetingPageLocators

@pytest.fixture
def open_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False, 
            slow_mo=1000,
            args=[
                "--use-fake-ui-for-media-stream",
                "--start-maximized"
            ]
        ) 
 
        context = browser.new_context(
            no_viewport=True,
            permissions=["camera", "microphone"]
        )
        page = context.new_page()
        yield page, context
        context.close()
        browser.close()

# Test đăng nhập
def test_login(open_browser):
    page, context = open_browser 
    login(page) 
    schedule_button = page.locator("text=Schedule a Meeting").first
    assert "dashboard" in page.url or schedule_button.is_visible()

# # Test tạo meeting
def test_create_meeting(open_browser):
    page, context = open_browser 
    login(page)  
    meeting_name, meeting_date, start_time, hour, minute = create_meeting(page)
    meeting_created_message = page.locator("text=Add schedule success")
    assert meeting_created_message.is_visible()
    
def test_start_meeting(open_browser):
    page, context = open_browser   
    login(page)  
    start_meeting(page, context)

def test_wait_for_user(open_browser):
    page, context = open_browser   
    login(page)  
    wait_for_user(page,context)
def test_share_video(open_browser):
    page, context = open_browser   
    login(page)  
    share_video(page, context)
    
def test_stop_share_video(open_browser):
    page, context = open_browser   
    login(page)  
    stop_share_video(page, context)