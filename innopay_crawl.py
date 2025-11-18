from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False, 
            args=["--start-maximized"] # 관리자 페이지는 보통 스텔스까지는 필요 없는 경우가 많음
        )
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        # 1. 로그인 페이지 이동 (주소를 정확히 입력하세요)
        innopay_url = "https://www.innopay.co.kr/admin/login" # (가상의 주소입니다. 실제 주소로 변경!)
        page.goto(innopay_url)

        # 2. 로그인 수행
        # TODO: 실제 아이디/비번 입력창의 selector를 찾아서 교체해야 함
        print("로그인 시도 중...")
        page.fill("input[name='user_id']", "내_아이디")    # 예: #userId, input[name='id'] 등
        page.fill("input[name='user_pw']", "내_비밀번호")  # 예: #userPw, input[name='password'] 등
        
        # 로그인 버튼 클릭
        page.click("button#loginBtn") # 예: #btnLogin, text="로그인"
        
        # 로그인 후 페이지 로딩 대기 (특정 요소가 뜰 때까지)
        page.wait_for_load_state("networkidle")
        print("로그인 완료!")

        # 3. 특정 메뉴로 이동
        # 클릭 -> 클릭으로 이동하거나, 그냥 URL로 바로 이동(goto)하는 게 편함
        page.goto("https://www.innopay.co.kr/admin/sales/list") # (가상의 목표 페이지 URL)
        
        # 4. 엑셀 다운로드 (가장 중요한 부분!)
        print("엑셀 다운로드 준비...")

        # Playwright는 클릭으로 다운로드가 발생할 때 이 구문 안에서 처리해야 합니다.
        try:
            with page.expect_download() as download_info:
                # TODO: 엑셀 다운로드 버튼 클릭
                # 예: 텍스트가 '엑셀 다운로드'인 버튼 클릭
                page.click("text=엑셀 다운로드") 
            
            download = download_info.value
            
            # 내 PC에 저장 (파일명 지정)
            save_path = f"./{download.suggested_filename}" # 원래 파일명대로 저장
            download.save_as(save_path)
            print(f"다운로드 성공! 저장 위치: {save_path}")
            
        except Exception as e:
            print(f"다운로드 실패: {e}")

        time.sleep(3)
        browser.close()

if __name__ == "__main__":
    run()