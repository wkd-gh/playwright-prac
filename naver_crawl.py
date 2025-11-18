from playwright.sync_api import sync_playwright
# from playwright_stealth import stealth_sync  # 스텔스 모듈 임포트 -> 캡챠 방지
import time

def naver_prac():
    # Playwright 시작
    with sync_playwright() as p: # -> with문을 쓰면 with문 안의 내용이 다 실행되면, 알아서 창이 꺼지고 알아서 리소스들을 정리해준다고 함
        # 브라우저 실행 
        # slow_mo는 각 동작 사이에 50ms의 지연을 주어 너무 빠르지 않게 설정
        # 브라우저를 띄울 때 '자동화 제어' 기능을 끄는 옵션을 넣습니다. -> 봇 탐지 무력화 핵심
        browser = p.chromium.launch(
            headless=False, 
            slow_mo=50,
            # browser.launch() 할 때 args=["--no-sandbox", "--disable-dev-shm-usage"] 이 두 옵션은 
            # 리눅스/도커 환경에서 거의 필수 부적처럼 넣어주시는 게 좋습니다. (메모리 공유 에러 방지)
            args=[
                "--disable-blink-features=AutomationControlled", 
                "--start-maximized",
                "--no-sandbox", 
                "--disable-dev-shm-usage"
            ]
        )    
        
        # 컨텍스트를 만들 때 일반 유저처럼 보이게 설정을 잡습니다.
        # no_viewport=True: Playwright는 기본적으로 화면 크기를 1280x720으로 고정해버립니다. 
        # 창을 최대화해도 내용은 1280x720 박스 안에 갇혀있게 되는데, 
        # 이 옵션을 켜야 "브라우저 창 크기 = 웹 페이지 크기"가 되어서 시원하게 보입니다.
        context = browser.new_context(
            # 유저 에이전트를 일반 크롬처럼 설정 (필요시 최신 버전으로 변경 가능)
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            no_viewport=True,
            locale="ko-KR"
        )

        # 새 탭(페이지) 열기
        page = context.new_page()

        # 가장 강력한 스텔스 스크립트
        # 사이트가 "navigator.webdriver" 값을 확인해서 봇인지 검사하는데,
        # 이 값을 undefined(모름)로 바꿔치기해서 사람인 척 속입니다.
        page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)
        
        # 원하는 사이트로 이동
        # wait_until="networkidle"는 페이지의 네트워크 활동이 잠잠해질 때까지 기다림
        try:
            page.goto("https://www.naver.com", wait_until="networkidle", timeout=10000)
        except TimeoutError:
            print("페이지 로딩 시간 10초가 초과됨")
        
        # 페이지 타이틀 출력
        print(f"페이지 제목: {page.title()}")

        # 페이지 스크롤 해보기
        for _ in range(8):
            page.keyboard.press("PageDown")
            time.sleep(0.2)
        
        # 스크린샷 찍기
        page.screenshot(path="naver_screenshot.png")

        # page.pause() # 브라우저가 바로 꺼지지 않게 일시정지 (Inspector가 뜹니다)
        
        # 브라우저 종료
        browser.close()

if __name__ == "__main__":
    naver_prac()





# page.locator("xpath=//input[@id='user_id']").fill("my_login_id")
# locator("//input[@type='file']").set_input_files("./myfile.xlsx")
# locator("//div[@id='menu']").hover()
# locator("//select[@id='year']").select_option("2024") (값이나 라벨로 선택)
# price = locator("//span[@class='price']").inner_text()
# img_src = locator("//img").get_attribute("src")
# if locator("//div[@id='popup']").is_visible():
#     if locator("//button").is_enabled(): ...

# 팝업이 뜰 때까지 최대 5초 기다림
# page.locator("//div[@id='popup']").wait_for(state="visible", timeout=5000)

# 강제로 JS로 버튼 클릭 (어떤 꼼수도 다 뚫음)
# page.locator("//button").evaluate("node => node.click()")
# 페이지 맨 밑으로 강제 스크롤
# page.evaluate("window.scrollTo(0, document.body.scrollHeight)"




