# 油電車大電池健檢｜網站

Streamlit 網站。主程式 `app.py`。

- `views/`：各頁（首頁、新手教學、篩車標準、查同款車、H13 報告、聯絡）
- `views/html/`：頁面內容
- `data/cars_public.csv`：公開資料（只有編號、車款、里程、等級；沒有車牌、價格、判斷分界）
- `assets/photos/`：實拍照片放這裡
- 聯絡按鈕：改 `ui.py` 裡的 `LINE_URL`（網址）和 `CONTACT_NAME`（畫面上的稱呼）；留言表單是 `FORM_URL`

本機試跑：`streamlit run app.py`
