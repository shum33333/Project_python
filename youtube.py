import yt_dlp

# YouTube 影片的 URL
url = "https://www.youtube.com/watch?v=F0xvpmI8N38&t=323s"

# 設置下載參數
ydl_opts = {
    'outtmpl': "非整年度資料的年度同期比分析",  # 影片保存名稱
}

# 下載影片
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("下載完成，影片已保存為 'Nostalgia trip back to childhood Childhood songs.mp4")
