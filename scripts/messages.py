# Source of truth for UI strings. Run `python3 scripts/messages.py` to regenerate messages/en.json and messages/vi.json.
import json, os

M = {
 "meta": {"description": ("Turn any picture into a jigsaw puzzle — as it is or as pixel art. Race the clock, answer art quizzes and challenge your friends.",
                           "Biến mọi bức ảnh thành tranh ghép — giữ nguyên hoặc dạng pixel art. Đua thời gian, giải đố nghệ thuật và thách đấu bạn bè.")},
 "footer": {
   "disclaimer": ("Legart is a non-commercial fan project. Not affiliated with or endorsed by the LEGO Group.",
                  "Legart là dự án phi thương mại. Không liên kết hay được bảo trợ bởi Tập đoàn LEGO."),
   "credits": ("Image credits", "Nguồn ảnh"), "privacy": ("Privacy", "Quyền riêng tư")},
 "nav": {"library": ("Library", "Thư viện"), "upload": ("My photo", "Ảnh của tôi"), "leaderboard": ("Rankings", "Xếp hạng"),
         "me": ("Me", "Tôi"), "login": ("Sign in", "Đăng nhập")},
 "home": {
   "title": ("Art jigsaw puzzles", "Ghép tranh nghệ thuật"),
   "subtitle": ("Masterpieces and your own photos cut into jigsaw pieces — piece them back together against the clock.",
                "Kiệt tác và ảnh của bạn được cắt thành mảnh ghép — ghép lại thật nhanh trước đồng hồ."),
   "ctaLibrary": ("Renaissance library", "Thư viện Phục Hưng"), "ctaUpload": ("Use my photo", "Dùng ảnh của tôi"),
   "badge": ("Creative playground", "Sân chơi sáng tạo"),
   "featured": ("Masterpieces", "Kiệt tác"), "seeAll": ("See all {count}", "Xem cả {count} tranh"),
   "how1": ("Pick a painting or upload a photo. Keep it as it is, or turn it into pixel art.", "Chọn một bức tranh hoặc tải ảnh lên. Giữ nguyên ảnh gốc hoặc đổi sang pixel art."),
   "how2": ("Choose pieces, square or jigsaw, and a difficulty. Then race the clock.", "Chọn số mảnh, mảnh vuông hay jigsaw và độ khó. Rồi đua với đồng hồ."),
   "how3": ("Answer the art quiz, share your time and challenge friends.", "Trả lời quiz nghệ thuật, chia sẻ thành tích và thách đấu bạn bè."),
   "continueTitle": ("Unfinished puzzle", "Tranh đang ghép dở"), "continue": ("Continue", "Chơi tiếp"),
   "joinTitle": ("Got a challenge code?", "Có mã thách đấu?"),
   "joinHint": ("Enter the 6-character code a friend sent you.", "Nhập mã 6 ký tự bạn bè gửi cho bạn."), "join": ("Go", "Vào")},
 "library": {
   "title": ("Renaissance library", "Thư viện Phục Hưng"),
   "subtitle": ("{count} public-domain masterpieces, each with its own quiz.", "{count} kiệt tác thuộc phạm vi công cộng, mỗi tranh có bộ câu hỏi riêng."),
   "unavailable": ("Coming back soon", "Tranh đang được cập nhật"),
   "unavailableHint": ("Pick another painting for now", "Bạn chọn tranh khác nhé"),
   "difficulty": {"easy": ("Relaxed", "Nhẹ nhàng"), "medium": ("Medium", "Vừa phải"), "hard": ("Tricky", "Khó nhằn"), "expert": ("Fiendish", "Cực khó")}},
 "upload": {
   "title": ("Use my photo", "Dùng ảnh của tôi"),
   "privacy": ("Your photo is processed on this device. It is only uploaded if you choose to save it to your account or create a challenge.",
               "Ảnh được xử lý ngay trên thiết bị này. Ảnh chỉ được tải lên khi bạn chọn lưu vào tài khoản hoặc tạo thử thách."),
   "pick": ("Choose a photo", "Chọn ảnh"), "change": ("Choose another photo", "Chọn ảnh khác"),
   "limits": ("JPG, PNG, WebP or HEIC up to 10 MB. Location data is removed.", "JPG, PNG, WebP hoặc HEIC tối đa 10 MB. Dữ liệu vị trí sẽ bị xoá."),
   "errType": ("That file is not an image.", "Tệp này không phải ảnh."), "errSize": ("The photo is larger than 10 MB.", "Ảnh lớn hơn 10 MB."),
   "errRead": ("This browser could not read the photo. Try a JPG or PNG.", "Trình duyệt không đọc được ảnh. Hãy thử JPG hoặc PNG."),
   "errSave": ("Could not save the photo.", "Không lưu được ảnh."),
   "aspect": ("Shape of the puzzle", "Khung tranh"), "tapToMove": ("Tap the photo to move the frame.", "Chạm vào ảnh để di chuyển khung."),
   "name": ("Name", "Tên"), "cloud": ("Also save to my account (private)", "Lưu vào tài khoản của tôi (riêng tư)"),
   "loginForCloud": ("Sign in to keep your photos across devices.", "Đăng nhập để giữ ảnh trên mọi thiết bị."),
   "save": ("Save and set up puzzle", "Lưu và thiết lập ván chơi"), "saving": ("Saving…", "Đang lưu…")},
 "setup": {
   "gridInfo": ("{rows} × {cols} = {pieces} pieces · {w} × {h} cells", "{rows} × {cols} = {pieces} mảnh · {w} × {h} ô màu"),
   "gridInfoPhoto": ("{rows} × {cols} = {pieces} pieces", "{rows} × {cols} = {pieces} mảnh"),
   "style": ("Picture style", "Kiểu tranh"),
   "styles": {"photo": ("Original", "Ảnh gốc"), "pixel": ("Pixel art", "Pixel art"), "brick": ("Bricks", "Gạch")},
   "detailPixel": ("Pixels on the long side", "Số pixel cạnh dài"),
   "paletteAuto": ("Colours from the picture", "Màu lấy từ ảnh"),
   "colorCount": ("Number of colours", "Số màu"),
   "advancedPhoto": ("Picture adjustments", "Chỉnh ảnh"),
   "pieces": ("Pieces", "Số mảnh"),
   "bigWarning": ("That many pieces get small on a phone — best on a tablet or computer.", "Nhiều mảnh như vậy sẽ rất nhỏ trên điện thoại — nên chơi trên máy tính bảng hoặc máy tính."),
   "shape": ("Piece shape", "Kiểu mảnh"), "shapes": {"square": ("Square", "Vuông"), "jigsaw": ("Jigsaw", "Jigsaw")},
   "mode": ("Difficulty", "Độ khó"), "modes": {"easy": ("Easy", "Dễ"), "hard": ("Hard", "Khó"), "expert": ("Expert", "Siêu khó")},
   "modeHelp": {
     "easy": ("No rotation, faint picture on the board, correct pieces lock with a ✓, edge pieces first, unlimited hints.",
              "Không xoay mảnh, ảnh mờ gợi ý trên bàn, mảnh đúng tự khoá có dấu ✓, mảnh viền ra trước, gợi ý không giới hạn."),
     "hard": ("Pieces are rotated (tap to turn). Correct pieces lock silently. Peeking costs 5 s, 3 hints at 10 s each. Score ×2.",
              "Mảnh bị xoay (chạm để xoay). Mảnh đúng tự khoá nhưng không báo. Xem ảnh gốc +5 giây, 3 gợi ý mỗi lần +10 giây. Điểm ×2."),
     "expert": ("Rotation, no grid, nothing locks and no feedback until the end. One 3-second peek (+15 s). Score ×3.",
                "Có xoay, không lưới, không khoá mảnh, không báo đúng sai đến cuối. Một lần xem ảnh 3 giây (+15 giây). Điểm ×3.")},
   "preview": ("Original picture", "Ảnh gốc"),
   "previews": {"always": ("Side by side", "Hiện song song"), "hold": ("Hold to peek", "Nhấn giữ để xem"), "off": ("Hidden", "Ẩn")},
   "peekPenalty": ("Each peek adds {s} s to your time.", "Mỗi lần xem cộng {s} giây vào thời gian."),
   "advanced": ("Style settings", "Tuỳ chỉnh kiểu tranh"), "detail": ("Studs on the long side", "Số nút gạch cạnh dài"),
   "palette": ("Colour palette", "Bảng màu"), "dithering": ("Dithering (smoother shading)", "Hoà trộn màu (chuyển sắc mượt hơn)"),
   "brightness": ("Brightness", "Độ sáng"), "contrast": ("Contrast", "Độ tương phản"), "saturation": ("Saturation", "Độ bão hoà"),
   "start": ("Start", "Bắt đầu")},
 "game": {
   "tray": ("Pieces", "Khay mảnh"), "trayEmpty": ("All pieces are on the table", "Mọi mảnh đã ở trên bàn"),
   "zoomOut": ("Zoom out", "Thu nhỏ"), "zoomFit": ("Fit to screen", "Vừa màn hình"), "zoomIn": ("Zoom in", "Phóng to"),
   "notYet": ("Not quite right yet — keep going!", "Chưa đúng hết — cố lên!"),
   "leaveConfirm": ("Leave the puzzle? You can continue later, but it will no longer count for rankings.",
                    "Rời ván chơi? Bạn có thể chơi tiếp sau, nhưng ván này sẽ không được xếp hạng."),
   "home": ("Home", "Trang chủ"), "quizTitle": ("Art quiz", "Câu đố nghệ thuật"), "back": ("Leave", "Thoát"),
   "moves": ("{n} moves", "{n} nước"), "peek": ("Peek at the original", "Xem ảnh gốc"),
   "peekHelp": ("Press and hold to see the original", "Nhấn giữ để xem ảnh gốc"),
   "hintHelp": ("Place one piece for you (+{s} s)", "Đặt hộ một mảnh (+{s} giây)"),
   "showRef": ("Show original", "Hiện ảnh gốc"), "hideRef": ("Hide", "Ẩn"),
   "refMosaic": ("Show styled picture", "Xem bản đã đổi kiểu"), "refPhoto": ("Show photo", "Xem ảnh chụp"), "reference": ("Original picture", "Ảnh gốc"),
   "building": ("Laying the bricks…", "Đang xếp gạch…"), "solved": ("Done!", "Hoàn thành!")},
 "quiz": {"progress": ("Question {n} of {total}", "Câu {n}/{total}"), "right": ("Correct!", "Chính xác!"), "wrong": ("Not quite.", "Chưa đúng."),
          "timeout": ("Time's up!", "Hết giờ!"), "next": ("Next question", "Câu tiếp theo"), "finish": ("See results", "Xem kết quả")},
 "result": {
   "myPicture": ("My picture", "Tranh của tôi"), "pieces": ("pieces", "mảnh"), "moves": ("Moves", "Số nước"), "quiz": ("Quiz", "Quiz"),
   "score": ("Score", "Điểm"), "cardSubtitle": ("Art jigsaw puzzle", "Tranh ghép nghệ thuật"), "guest": ("Guest", "Khách"),
   "shareText": ("I rebuilt {title} in {time} on Legart. Can you beat me?", "Mình đã ghép xong {title} trong {time} trên Legart. Bạn có nhanh hơn không?"),
   "downloaded": ("Image saved — post it from your gallery.", "Đã lưu ảnh — hãy đăng từ thư viện ảnh của bạn."),
   "error": ("Something went wrong:", "Có lỗi:"), "penalty": ("includes {time} of penalties", "đã gồm {time} thời gian phạt"),
   "newRecord": ("New personal best!", "Kỷ lục cá nhân mới!"), "rank": ("Rank #{rank} on the leaderboard", "Hạng #{rank} trên bảng xếp hạng"),
   "unranked": ("Saved, but not ranked (game was paused or resumed).", "Đã lưu nhưng không xếp hạng (ván bị tạm dừng hoặc chơi tiếp)."),
   "flagged": ("Saved, but this time could not be verified for the rankings.", "Đã lưu nhưng thời gian này không xác minh được để xếp hạng."),
   "loginToRank": ("Sign in to appear on the leaderboards.", "Đăng nhập để có tên trên bảng xếp hạng."),
   "share": ("Share your achievement", "Chia sẻ thành tích"), "sharePost": ("Share image", "Chia sẻ ảnh"), "shareStory": ("Story format", "Dạng Story"),
   "publish": ("Create a public link", "Tạo link công khai"), "copy": ("Copy link", "Sao chép link"), "copied": ("Link copied.", "Đã sao chép link."),
   "challengeTitle": ("Who is faster?", "Ai nhanh hơn?"),
   "challengeHelp": ("Create a challenge: friends get exactly the same shuffle and their times go on one board for 7 days.",
                     "Tạo thử thách: bạn bè nhận đúng bộ xáo trộn này và thời gian của mọi người ghi chung một bảng trong 7 ngày."),
   "customQuestion": ("Add your own quiz question (optional)", "Thêm câu đố của bạn (tuỳ chọn)"),
   "qQuestion": ("Question about your photo", "Câu hỏi về bức ảnh"), "qCorrect": ("Correct answer", "Đáp án đúng"), "qWrong": ("Wrong answer", "Đáp án sai"),
   "createChallenge": ("Create challenge link", "Tạo link thách đấu"), "viewChallenge": ("Open challenge page", "Mở trang thử thách"),
   "again": ("Play again", "Chơi lại"), "other": ("Another painting", "Tranh khác")},
 "challenge": {
   "title": ("Challenge", "Thách đấu"), "ogDescription": ("Rebuild “{title}” ({pieces} pieces). Can you beat the best time?", "Ghép lại “{title}” ({pieces} mảnh). Bạn có phá được kỷ lục?"),
   "noBackend": ("Challenges need the online backend, which is not configured on this server.", "Thử thách cần backend trực tuyến, máy chủ này chưa cấu hình."),
   "untitled": ("A friend's photo", "Ảnh của một người bạn"), "pieces": ("pieces", "mảnh"),
   "expired": ("This challenge has ended.", "Thử thách này đã kết thúc."), "leaderboard": ("Times", "Bảng thời gian"),
   "empty": ("No times yet — be the first!", "Chưa có ai — hãy là người đầu tiên!"), "guest": ("guest", "khách"),
   "expires": ("Open until {date}", "Mở đến {date}"), "nickname": ("Your nickname", "Biệt danh của bạn"),
   "guestNote": ("Playing as a guest. Sign in to keep your history.", "Bạn đang chơi với tư cách khách. Đăng nhập để lưu lịch sử."),
   "play": ("Accept the challenge", "Nhận thách đấu")},
 "sharePage": {
   "ogTitle": ("{name} finished in {time}", "{name} đã ghép xong trong {time}"),
   "ogDescription": ("“{title}” as a {pieces}-piece puzzle on Legart.", "“{title}” — tranh ghép {pieces} mảnh trên Legart."),
   "headline": ("{name} rebuilt this in {time}.", "{name} đã ghép xong trong {time}."),
   "acceptChallenge": ("Accept the challenge", "Nhận thách đấu"), "tryIt": ("Try this puzzle", "Thử ghép tranh này")},
 "leaderboard": {
   "noBackend": ("Leaderboards need the online backend, which is not configured on this server.", "Bảng xếp hạng cần backend trực tuyến, máy chủ này chưa cấu hình."),
   "title": ("Leaderboards", "Bảng xếp hạng"), "pieces": ("pieces", "mảnh"),
   "noPreview": ("Without side-by-side original", "Không hiện ảnh gốc song song"), "withPreview": ("With side-by-side original 👁", "Có hiện ảnh gốc song song 👁"),
   "allTime": ("All time", "Mọi thời điểm"), "week": ("This week", "Tuần này"),
   "error": ("Could not load the leaderboard.", "Không tải được bảng xếp hạng."), "empty": ("No ranked times yet.", "Chưa có thành tích xếp hạng."),
   "rules": ("Only signed-in players' verified games count. Times include penalties. One entry per player.",
             "Chỉ tính ván đã xác minh của người chơi đăng nhập. Thời gian đã gồm phạt. Mỗi người một dòng.")},
 "login": {
   "noBackend": ("Sign-in is not configured on this server.", "Máy chủ này chưa cấu hình đăng nhập."),
   "title": ("Sign in", "Đăng nhập"),
   "why": ("Save photos to your account, keep your history on every device, appear on leaderboards and create challenges.",
           "Lưu ảnh vào tài khoản, giữ lịch sử trên mọi thiết bị, có tên trên bảng xếp hạng và tạo thử thách."),
   "google": ("Continue with Google", "Tiếp tục với Google"), "facebook": ("Continue with Facebook", "Tiếp tục với Facebook"),
   "or": ("or get a sign-in link by email", "hoặc nhận link đăng nhập qua email"),
   "magic": ("Email me a sign-in link", "Gửi link đăng nhập"), "sent": ("Check {email} for your sign-in link.", "Hãy kiểm tra {email} để lấy link đăng nhập.")},
 "credits": {
   "title": ("Image credits", "Nguồn ảnh"),
   "intro": ("All library paintings are in the public domain. Reproductions come from Wikimedia Commons; follow the links for photographers, museums and licence details.",
             "Mọi tranh trong thư viện thuộc phạm vi công cộng. Ảnh chụp lấy từ Wikimedia Commons; xem link để biết người chụp, bảo tàng và giấy phép."),
   "license": ("source & licence", "nguồn & giấy phép"),
   "trademark": ("LEGO® is a trademark of the LEGO Group, which does not sponsor, authorise or endorse this site.",
                 "LEGO® là nhãn hiệu của Tập đoàn LEGO; tập đoàn không tài trợ, cấp phép hay bảo trợ trang này.")},
 "privacy": {
   "title": ("Privacy", "Quyền riêng tư"),
   "local": ("Without an account, your photos, history and records stay in this browser (IndexedDB). Nothing is uploaded.",
             "Khi không đăng nhập, ảnh, lịch sử và kỷ lục chỉ nằm trong trình duyệt này (IndexedDB). Không có gì được tải lên."),
   "cloud": ("With an account, photos you choose to save are stored privately and only you can open them. Location data (EXIF) is removed before upload.",
             "Khi đăng nhập, ảnh bạn chọn lưu được giữ riêng tư, chỉ bạn mở được. Dữ liệu vị trí (EXIF) bị xoá trước khi tải lên."),
   "public": ("Challenges and share links are public: anyone with the link can see the picture, your display name and your time.",
              "Thử thách và link chia sẻ là công khai: ai có link đều xem được ảnh, tên hiển thị và thời gian của bạn."),
   "delete": ("You can delete photos at any time and delete your account (with all data) from the “Me” page.",
              "Bạn có thể xoá ảnh bất kỳ lúc nào và xoá tài khoản (kèm toàn bộ dữ liệu) ở trang “Tôi”."),
   "analytics": ("This site uses no advertising or tracking cookies.", "Trang này không dùng quảng cáo hay cookie theo dõi.")},
 "loading": {"text": ("Getting your puzzle ready…", "Đang chuẩn bị tranh ghép…")},
 "problems": {
   "missing-library-image": {
     "title": ("This painting is being touched up", "Bức tranh này đang được cập nhật"),
     "text": ("It will be back soon. In the meantime, pick another one from the library.", "Tranh sẽ sớm quay lại. Trong lúc chờ, bạn chọn một bức khác trong thư viện nhé.")},
   "not-found": {
     "title": ("We couldn't find this picture", "Không tìm thấy bức tranh này"),
     "text": ("It may have been removed from the library or deleted.", "Có thể tranh đã được gỡ khỏi thư viện hoặc đã bị xoá.")},
   "login-required": {
     "title": ("Sign in to open this picture", "Đăng nhập để mở bức tranh này"),
     "text": ("This photo is saved in your account, so only you can open it.", "Ảnh này được lưu trong tài khoản của bạn nên chỉ bạn mở được.")},
   "load-failed": {
     "title": ("The picture didn't load", "Chưa tải được bức tranh"),
     "text": ("Check your internet connection and try again.", "Bạn kiểm tra kết nối mạng rồi thử lại nhé.")},
   "no-config": {
     "title": ("No puzzle yet", "Chưa có ván chơi nào"),
     "text": ("Choose a picture to start a new puzzle.", "Chọn một bức tranh để bắt đầu ván mới.")},
   "no-source": {
     "title": ("Choose a picture first", "Hãy chọn một bức tranh trước"),
     "text": ("Pick a painting from the library or use one of your photos.", "Chọn một bức trong thư viện hoặc dùng ảnh của bạn.")},
   "actions": {"library": ("Go to the library", "Đến thư viện"), "retry": ("Try again", "Thử lại"), "login": ("Sign in", "Đăng nhập")}},
 "notFound": {"title": ("This page fell apart.", "Trang này đã vỡ vụn."), "home": ("Back home", "Về trang chủ")},
 "me": {
   "title": ("My Legart", "Legart của tôi"), "saved": ("Saved.", "Đã lưu."), "synced": ("{n} games copied to your account.", "Đã chép {n} ván vào tài khoản."),
   "deleteConfirm": ("Delete your account, uploaded photos and online history? This cannot be undone.", "Xoá tài khoản, ảnh đã tải lên và lịch sử trực tuyến? Không thể hoàn tác."),
   "deleted": ("Your account has been deleted.", "Tài khoản đã bị xoá."),
   "clearConfirm": ("Clear the history stored on this device?", "Xoá lịch sử lưu trên thiết bị này?"),
   "displayName": ("Display name (shown on leaderboards)", "Tên hiển thị (hiện trên bảng xếp hạng)"), "save": ("Save", "Lưu"),
   "sync": ("Copy this device's history to my account", "Chép lịch sử trên máy này vào tài khoản"), "logout": ("Sign out", "Đăng xuất"),
   "deleteAccount": ("Delete account", "Xoá tài khoản"),
   "guestInfo": ("You are playing as a guest. Your records are saved on this device.", "Bạn đang chơi với tư cách khách. Thành tích được lưu trên thiết bị này."),
   "login": ("Sign in", "Đăng nhập"), "offlineInfo": ("Records are saved on this device.", "Thành tích được lưu trên thiết bị này."),
   "finished": ("Puzzles", "Tranh đã ghép"), "totalTime": ("Time played", "Thời gian chơi"), "badges": ("Badges", "Huy hiệu"),
   "myImages": ("My photos", "Ảnh của tôi"), "noImages": ("No photos yet.", "Chưa có ảnh nào."), "uploadOne": ("Upload one", "Tải ảnh lên"),
   "delete": ("Delete", "Xoá"), "bests": ("Personal bests", "Kỷ lục cá nhân"), "noGames": ("No finished puzzles yet.", "Chưa ghép xong tranh nào."),
   "history": ("History", "Lịch sử"), "clear": ("Clear", "Xoá"),
   "status": {"local": ("on this device", "trên máy"), "ranked": ("ranked", "đã xếp hạng"), "unranked": ("unranked", "không xếp hạng"), "flagged": ("unverified", "chưa xác minh")}},
}

def build(node, idx):
    if isinstance(node, tuple):
        return node[idx]
    return {k: build(v, idx) for k, v in node.items()}

root = os.path.join(os.path.dirname(__file__), "..", "messages")
os.makedirs(root, exist_ok=True)
for idx, loc in enumerate(["en", "vi"]):
    with open(os.path.join(root, f"{loc}.json"), "w", encoding="utf-8") as f:
        json.dump(build(M, idx), f, ensure_ascii=False, indent=2)
        f.write("\n")
print("messages written")
