
class LoginPageLocators:
    EMAIL_INPUT = "#email"
    PASSWORD_INPUT = "#password"
    SIGNIN_BUTTON = "//button[normalize-space(text())='Sign in']"

class MeetingPageLocators:
    SCHEDULE_BUTTON = "//button[normalize-space()='Schedule a Meeting']"
    TOPIC_INPUT = "//label[contains(text(), 'Topic')]/following::input[contains(@class,'p-filled')]"
    DESCRIPTION_TEXTAREA = "//label[contains(text(), 'Description')]/following::textarea[@rows='3']"
    DATE_INPUT = "//span[contains(@class, 'p-calendar')]/input"
    START_TIME_DROPDOWN = "//span[@id='pn_id_1_label']"
    START_TIME_OPTION = "//li[contains(@aria-label, '{time}')]"
    DURATION_HOUR_DROPDOWN = "//span[@id='pn_id_2_label']"
    DURATION_HOUR_OPTION = "//li[@aria-label='{hours}']"
    DURATION_MINUTE_DROPDOWN = "//span[@id='pn_id_3_label']"
    DURATION_MINUTE_OPTION = "//li[@aria-label='{minutes}']"
    CHECKBOX = "//div[contains(@class, 'p-checkbox-box')]"
    CREATE_BUTTON = "//button[normalize-space()='Create']"
    USERNAME_INPUT = "//div[contains(@class,'pt-1 pb-2')]/input"
    JOIN_BUTTON = "//button[contains(text(), '{button_text}')]"
    MEETING_LINK = (
        "(//div[normalize-space(text())='{date}']"
        "   /following::div[normalize-space(text())='{time}'][1]"
        "   /ancestor::div[contains(@class, 'w-1/5')]"
        "   /following-sibling::div[contains(@class,'w-3/5')]"
        "   //div[normalize-space(text())='{name}']"
        "   /following-sibling::div"
        "   //div[contains(text(), 'https://')])[1]"
    )
    # MEETING_LINK = "//div[normalize-space(text())='Nov 20, 2025']//.. //div[normalize-space(text())='Test']//..//..//div[contains(text(),"https://conference.tma.com.vn/live/")]"

    LINK_ROW= ("//div[contains(@class, 'flex items-center gap-2')]"
                "/div[contains(text(), '{link}')]"
                "/ancestor::div[contains(@class,'lg:flex')]")
    LINK_DELETE_BUTTON = LINK_ROW + "/div/button[contains(text(), 'Delete')]"

    CONFIRM_DELETE_BUTTON = ("//div[contains(@class, 'flow-root ng-tns-c3884665162-1')]"
                             "/div/button[contains(@class,'flex-none')]")
    CONFIRM_DELETE = "//div[contains(@class, 'flow-root')]/div/button[contains(@class,'flex-none')]"
    MEETING_IFRAME = "iframe#jitsiConferenceFrame0"
    LAYOUT_WRAPPER = "#layout_wrapper"
    CONTEXT_MENU_BUTTON = "div.toolbox-button-wth-dialog.context-menu"
    END_MEETING_BUTTON = "//button[normalize-space()='End meeting for all']"
    BUTTON_START = LINK_ROW + "/div/button[contains(text(), 'Start')]"
    SHARE_VIDEO_BUTTON = "//div[@aria-label='Share video']"
    SHARE_BUTTON = "button:has-text('Share')"
    CANCEL_BUTTON = "button:has-text('Cancel')"
    INPUT_VIDEO = 'input[placeholder="YouTube link or direct video link"]'
    SHARE_VIDEO_DIALOG = '[role="dialog"][aria-label="Share video"]'