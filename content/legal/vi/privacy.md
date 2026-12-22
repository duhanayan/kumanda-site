# Chính sách quyền riêng tư

**League Remote**: điều khiển Liên Minh Huyền Thoại bằng điện thoại (ứng dụng máy tính và ứng dụng iOS/Android)

Ngày có hiệu lực: **2026-12-19**

*Đây là bản dịch. Nếu có khác biệt so với [bản tiếng Anh](../privacy.html), bản tiếng Anh sẽ được áp dụng.*

## Tóm tắt

League Remote không bán hay chia sẻ dữ liệu cá nhân. Không có tài khoản và không có quảng cáo. Dữ liệu trò chơi
của bạn chỉ nằm giữa điện thoại và máy tính của chính bạn trong mạng cục bộ. Thông báo iPhone tùy chọn đi qua
một máy chủ chuyển tiếp nhỏ không lưu lại gì (xem mục "Thông báo đẩy" bên dưới), các ứng dụng gửi báo cáo chẩn
đoán, còn ứng dụng điện thoại gửi thống kê sử dụng ẩn danh qua Google Analytics for Firebase. Cả hai đều không
chứa Riot ID, trò chuyện, bạn bè hay thông tin cá nhân nào khác và đều có thể tắt bất cứ lúc nào (xem mục "Báo
cáo chẩn đoán" và "Thống kê sử dụng" bên dưới).

## Cách League Remote hoạt động

- **Ứng dụng máy tính** chạy trên máy tính của chính bạn. Ứng dụng giao tiếp với client Liên Minh Huyền Thoại đang
  chạy trên cùng máy tính đó (qua API cục bộ của client tại `127.0.0.1`) và cung cấp giao diện League Remote
  trong mạng cục bộ của bạn.
- **Ứng dụng điện thoại** kết nối trực tiếp với ứng dụng máy tính đó qua mạng cục bộ
  của bạn (Wi-Fi). Không có dữ liệu nào đi qua máy chủ do nhà phát triển vận hành, ngoại trừ
  thông báo iPhone tùy chọn (xem mục "Thông báo đẩy" bên dưới).

## Dữ liệu chúng tôi thu thập

**Chỉ có báo cáo chẩn đoán và thống kê sử dụng ẩn danh.** Nhà phát triển không thu thập tên, Riot ID, lịch sử
đấu, bạn bè hay trò chuyện. Cả hai được mô tả trong mục "Báo cáo chẩn đoán" và "Thống kê sử dụng" bên dưới. Máy
chủ chuyển tiếp thông báo được mô tả bên dưới chỉ chuyển tin nhắn tới Apple và không giữ lại gì.

## Dữ liệu được xử lý trên thiết bị của chính bạn

Để hoạt động, League Remote xử lý một số dữ liệu cục bộ. Dữ liệu này không bao giờ rời khỏi thiết bị hoặc mạng của bạn,
ngoại trừ trường hợp được mô tả trong mục "Thông báo đẩy" bên dưới:

- **Dữ liệu client Liên Minh** (sảnh chờ, chọn tướng, bạn bè, trò chuyện, thông tin trận đấu) được đọc từ
  client Liên Minh trên máy tính của bạn và hiển thị trên điện thoại. Ứng dụng điện thoại không lưu trữ dữ liệu này quá mức
  cần thiết để hiển thị.
- **Khóa truy cập:** việc ghép nối tạo ra một khóa truy cập ngẫu nhiên được lưu trên máy tính của bạn (`.kumanda_key`)
  và trên điện thoại, để chỉ các thiết bị đã ghép nối mới có thể điều khiển ứng dụng máy tính.
- **Cài đặt** như ngôn ngữ, địa chỉ máy tính và các thiết lập sẵn của chế độ tự động được lưu cục bộ
  trên điện thoại hoặc máy tính của bạn.
- **Nhật ký gỡ lỗi tùy chọn** (nếu có) chỉ được ghi vào thư mục dữ liệu League Remote trên máy tính của bạn và
  không bao giờ được tải lên.

## Kết nối Internet do ứng dụng máy tính thực hiện

Ứng dụng máy tính gửi một vài yêu cầu đến các máy chủ công khai. Không yêu cầu nào chứa Riot ID, dữ liệu trò chơi,
khóa truy cập hay bất kỳ dữ liệu cá nhân nào khác của bạn; giống như mọi yêu cầu web, chúng để lộ địa chỉ IP của bạn cho
máy chủ mà bạn kết nối tới:

- **Cập nhật:** ứng dụng đóng gói kiểm tra GitHub (`api.github.com`) để tìm phiên bản League Remote mới hơn khi khởi động
  và mỗi 2 giờ, rồi tải xuống từ GitHub. Chạy từ mã nguồn hoặc đặt
  `KUMANDA_NO_UPDATE=1` sẽ tắt tính năng này.
- **Tên chế độ chơi:** bản dịch chính thức của tên các chế độ chơi được tải xuống từ CommunityDragon
  (`raw.communitydragon.org`), một bản sao công khai của dữ liệu trò chơi Liên Minh Huyền Thoại, theo ngôn ngữ
  của điện thoại.

Ứng dụng điện thoại chỉ kết nối với máy tính của chính bạn; phông chữ được đóng gói sẵn và hình ảnh trò chơi
lấy từ máy tính của bạn. Ngoại lệ duy nhất là chế độ demo của ứng dụng điện thoại, chế độ này tải
hình ảnh tướng và biểu tượng từ CommunityDragon.

## Báo cáo chẩn đoán

Để tìm và khắc phục lỗi cũng như những chỗ chạy chậm, ứng dụng điện thoại và ứng dụng máy tính gửi báo cáo chẩn
đoán tới máy chủ báo cáo của nhà phát triển (`reports.leagueremote.com`). Cloudflare lưu trữ máy chủ này với tư
cách nhà cung cấp dịch vụ và có thể xử lý dữ liệu bên ngoài quốc gia của bạn.

- **Những gì được gửi:** báo cáo lỗi (loại lỗi, vị trí xảy ra lỗi trong mã ứng dụng, màn hình bạn đang mở và các
  dòng nhật ký gần đây của ứng dụng) và bản tóm tắt hiệu năng (các màn hình chạy mượt đến đâu, pin và nhiệt độ,
  tốc độ, mức dùng bộ nhớ), kèm theo phiên bản ứng dụng, hệ điều hành, mẫu thiết bị và một mã cài đặt ngẫu nhiên
  không liên kết với bạn hay tài khoản Riot của bạn.
- **Những gì không bao giờ được gửi:** Riot ID, tên người chơi, bạn bè, trò chuyện, chi tiết trận đấu, khóa truy
  cập của bạn, mật khẩu hay địa chỉ email. Địa chỉ IP của bạn không được lưu lại.
- **Mục đích và cơ sở pháp lý:** giữ cho các ứng dụng hoạt động tốt và nhanh, đây là lợi ích hợp pháp của nhà
  phát triển (GDPR của EU, KVKK của Thổ Nhĩ Kỳ). Báo cáo không được dùng để quảng cáo hay lập hồ sơ người dùng,
  cũng không được bán hay chia sẻ.
- **Thời gian lưu:** báo cáo được tự động xóa sau tối đa 180 ngày.
- **Cách tắt:** có một công tắc cho báo cáo lỗi và một công tắc cho thống kê hiệu năng, trong ứng dụng điện
  thoại tại **Hồ sơ → Chẩn đoán** và trong cửa sổ ứng dụng máy tính tại **Chẩn đoán**. Tắt công tắc sẽ dừng gửi
  ngay lập tức.

## Thống kê sử dụng (ứng dụng điện thoại)

Để biết tính năng nào được dùng và chỗ nào trong ứng dụng khó dùng, ứng dụng điện thoại gửi thống kê sử dụng ẩn
danh tới Google Analytics for Firebase (Google đóng vai trò nhà cung cấp dịch vụ và có thể xử lý dữ liệu bên
ngoài quốc gia của bạn).

- **Những gì được gửi:** bạn mở màn hình và thẻ nào và trong bao lâu, bạn dùng nút và lệnh nào (ví dụ "Tìm
  Trận", "Khóa", "Ghép nối"), chế độ chơi và mã tướng liên quan, mã lỗi, số lần và thời lượng, kèm theo phiên
  bản ứng dụng, hệ điều hành, mẫu thiết bị, ngôn ngữ, quốc gia ước tính (do Google suy ra từ địa chỉ IP, Google
  không lưu địa chỉ này) và một mã phiên bản ứng dụng ngẫu nhiên không liên kết với bạn hay tài khoản Riot của
  bạn.
- **Những gì không bao giờ được gửi:** Riot ID, tên người chơi hay bạn bè, nội dung trò chuyện, mã tài khoản,
  tên hay địa chỉ của máy tính, khóa truy cập của bạn, mật khẩu hay địa chỉ email. Mã nhận dạng quảng cáo không
  được thu thập, và dữ liệu không được dùng để quảng cáo, theo dõi giữa các ứng dụng hay lập hồ sơ người dùng.
- **Mục đích và cơ sở pháp lý:** cải thiện ứng dụng, đây là lợi ích hợp pháp của nhà phát triển (GDPR của EU,
  KVKK của Thổ Nhĩ Kỳ).
- **Thời gian lưu:** Google lưu dữ liệu sự kiện trong 2 tháng.
- **Cách tắt:** trong ứng dụng điện thoại tại **Hồ sơ → Chẩn đoán → Chia sẻ thống kê sử dụng**. Tắt đi sẽ dừng
  gửi ngay lập tức. Chế độ demo chỉ ghi lại việc chế độ này được bắt đầu và kết thúc.

## Quyền truy cập

- **Máy ảnh:** chỉ dùng để quét mã QR ghép nối do ứng dụng máy tính hiển thị. Không có ảnh hay video nào được
  chụp, lưu trữ hoặc gửi đi.
- **Mạng cục bộ:** dùng để tìm và kết nối với ứng dụng máy tính League Remote trong mạng của chính bạn.
- **Thông báo (tùy chọn):** dùng để báo cho bạn khi tìm thấy trận hoặc khi đến lượt bạn
  chọn hoặc cấm tướng. Bạn có thể từ chối hoặc thu hồi quyền này bất cứ lúc nào.

## Thông báo đẩy (tùy chọn, iPhone)

Nếu bạn bật thông báo trên iPhone, ứng dụng sẽ đăng ký các mã thông báo đẩy của Apple với ứng dụng máy tính **của chính bạn**.
Các mã này chỉ được lưu trên máy tính của bạn (trong thư mục dữ liệu League Remote). Khi tìm thấy trận, khi đến lượt bạn hoặc khi
Live Activity trên màn hình khóa thay đổi, máy tính của bạn gửi một yêu cầu ngắn tới máy chủ chuyển tiếp thông báo đẩy của League Remote
(`push.leagueremote.com`), máy chủ này chuyển tiếp yêu cầu tới dịch vụ Apple Push Notification service (APNs). Apple yêu cầu khóa gửi
phải nằm trong tay nhà phát triển, vì vậy mới cần máy chủ chuyển tiếp.

Mỗi yêu cầu tới máy chủ chuyển tiếp chỉ chứa: mã thông báo đẩy, sự kiện (ví dụ "đã tìm thấy trận" hoặc "đến lượt bạn"), tên hàng chờ,
tên tướng bạn đã chọn, giai đoạn và bộ đếm giờ của giai đoạn đó, cùng địa chỉ mạng cục bộ của máy tính bạn (để khi chạm vào thông báo
sẽ mở đúng máy tính). Yêu cầu không chứa Riot ID, tên triệu hồi sư, trò chuyện, bạn bè hay lịch sử đấu của bạn. Nội dung thông báo
là các cụm từ cố định được tích hợp sẵn trong ứng dụng.

Máy chủ chuyển tiếp không lưu trạng thái: nó không lưu trữ hay ghi nhật ký yêu cầu và không giữ lại gì sau khi chuyển thông báo
tới Apple. Máy chủ chạy trên Cloudflare Workers, nền tảng này có thể lưu nhật ký kỹ thuật tiêu chuẩn (như địa chỉ IP) theo chính sách
quyền riêng tư của riêng họ. Nếu bạn tự thiết lập khóa APNs của mình trên máy tính, thông báo sẽ đi thẳng từ máy tính của bạn
tới Apple và máy chủ chuyển tiếp không được sử dụng. Tắt thông báo trong ứng dụng hoặc đặt `KUMANDA_PUSH_RELAY=off` sẽ dừng
mọi yêu cầu tới máy chủ chuyển tiếp. Trên Android,
thông báo do chính ứng dụng tạo ra; không sử dụng dịch vụ đẩy nào. Khi thông báo
được bật, một dịch vụ chạy nền giữ kết nối tới máy tính của chính bạn để ứng dụng có thể nhận biết
khi tìm thấy trận hoặc đến lượt bạn; dịch vụ này chỉ kết nối với máy tính của bạn.

## Bên thứ ba

League Remote không tích hợp SDK quảng cáo hay theo dõi giữa các ứng dụng. Ứng dụng điện thoại tích hợp Google
Analytics for Firebase để thu thống kê sử dụng ẩn danh (xem mục "Thống kê sử dụng" ở trên). Ngoài client Liên
Minh trên máy tính của bạn và Live Client Data API cục bộ của trò chơi, League Remote giao tiếp với GitHub và
CommunityDragon (xem mục "Kết nối Internet" ở trên), máy chủ báo cáo của nhà phát triển (chạy trên Cloudflare),
Google Analytics for Firebase và, nếu bạn bật thông báo iPhone, máy chủ chuyển tiếp thông báo đẩy của League
Remote (chạy trên Cloudflare Workers) cùng Apple APNs. Việc bạn sử dụng Liên Minh Huyền Thoại tuân theo các điều
khoản và chính sách quyền riêng tư riêng của Riot Games.

## Trẻ em

League Remote không hướng đến trẻ em và không cố ý thu thập dữ liệu cá nhân của trẻ em.

## Thay đổi

Nếu chính sách này thay đổi, phiên bản cập nhật sẽ được công bố tại địa chỉ này với ngày có hiệu lực
mới.

## Liên hệ

Câu hỏi hoặc yêu cầu: mở một issue tại
<https://github.com/duhanayan/league-remote-desktop/issues>. Phiên bản hiện hành của chính sách này có tại
<https://leagueremote.com/privacy.html>.

*League Remote không được Riot Games xác nhận và không phản ánh quan điểm hay ý kiến của Riot Games hoặc
bất kỳ ai tham gia chính thức vào việc sản xuất hay quản lý các tài sản của Riot Games. Riot Games và tất cả
các tài sản liên quan là nhãn hiệu hoặc nhãn hiệu đã đăng ký của Riot Games, Inc.*
