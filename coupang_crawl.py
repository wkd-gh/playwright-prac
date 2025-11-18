from playwright.sync_api import sync_playwright
import time
import random

def run():
    with sync_playwright() as p:
        # 1. 브라우저 설정 (스텔스 + 전체화면)
        browser = p.chromium.launch(
            headless=False, 
            args=["--disable-blink-features=AutomationControlled", "--start-maximized"]
        )
        
        context = browser.new_context(
            no_viewport=True,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            locale="ko-KR"
        )
        
        page = context.new_page()
        
        # 스텔스 스크립트
        page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        # 2. 쿠팡 이동 및 검색
        try:
            page.goto("https://www.coupang.com", wait_until="domcontentloaded")
            time.sleep(random.uniform(1, 2)) # 사람처럼 보이게 랜덤 대기

            # 검색창 찾기 및 입력
            page.locator("input#headerSearchKeyword").fill("닥터 33")
            time.sleep(0.5)
            page.keyboard.press("Enter")
            
            # 검색 결과 로딩 대기
            page.wait_for_selector("ul#productList", timeout=10000)
            print("검색 결과 로딩 완료")
            
        except Exception as e:
            print(f"접속 또는 검색 중 오류: {e}")
            browser.close()
            return

        # 3. 데이터 추출 (상위 5개만 예시로)
        # 쿠팡의 상품 리스트 아이템들을 찾습니다.
        products = page.locator("li.search-product").all()
        
        print(f"검색된 상품 개수: {len(products)}개 (상위 5개만 출력합니다)")
        print("-" * 50)

        for idx, product in enumerate(products[:5]):
            try:
                # 상품명
                name = product.locator("div.name").inner_text()
                
                # 가격 (가격 정보가 없는 경우 대비)
                if product.locator("strong.price-value").count() > 0:
                    price = product.locator("strong.price-value").inner_text()
                else:
                    price = "품절/가격정보없음"
                
                # 리뷰 수
                if product.locator("span.rating-total-count").count() > 0:
                    review_cnt = product.locator("span.rating-total-count").inner_text()
                else:
                    review_cnt = "(0)"

                print(f"[{idx+1}] {name}")
                print(f"가격: {price}원 | 리뷰: {review_cnt}")
                print("-" * 30)
                
            except Exception as e:
                print(f"상품 파싱 중 에러: {e}")

        # (필요시) 여기서 browser.close()를 하지 않고 page.pause()를 걸어 내용을 더 살펴볼 수 있음
        browser.close()

if __name__ == "__main__":
    run()