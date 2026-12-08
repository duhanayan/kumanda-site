# Chính sách quyền riêng tư

**Kumanda**: điều khiển Liên Minh Huyền Thoại bằng điện thoại (ứng dụng máy tính, ứng dụng iOS/Android và giao diện web)

Ngày có hiệu lực: **2026-12-07**

*Đây là bản dịch. Nếu có khác biệt so với [bản tiếng Anh](../privacy.html), bản tiếng Anh sẽ được áp dụng.*

## Tóm tắt

Kumanda không thu thập, bán hay chia sẻ bất kỳ dữ liệu cá nhân nào. Không có tài khoản, không có phân tích,
không có quảng cáo, không có theo dõi và không có máy chủ đám mây Kumanda. Dữ liệu trò chơi của bạn chỉ nằm giữa điện thoại
và máy tính của chính bạn trong mạng cục bộ.

## Cách Kumanda hoạt động

- **Ứng dụng máy tính** chạy trên máy tính của chính bạn. Ứng dụng giao tiếp với client Liên Minh Huyền Thoại đang
  chạy trên cùng máy tính đó (qua API cục bộ của client tại `127.0.0.1`) và cung cấp giao diện Kumanda
  trong mạng cục bộ của bạn.
- **Ứng dụng điện thoại** và **giao diện web** kết nối trực tiếp với ứng dụng máy tính đó qua mạng cục bộ
  của bạn (Wi-Fi). Không có dữ liệu nào đi qua máy chủ do nhà phát triển vận hành.

## Dữ liệu chúng tôi thu thập

**Không có.** Nhà phát triển không nhận bất kỳ dữ liệu nào từ Kumanda: không có tên, không có Riot ID, không có dữ liệu
trận đấu, không có mã định danh thiết bị, không có thống kê sử dụng và không có báo cáo sự cố.

## Dữ liệu được xử lý trên thiết bị của chính bạn

Để hoạt động, Kumanda xử lý một số dữ liệu cục bộ. Dữ liệu này không bao giờ rời khỏi thiết bị hoặc mạng của bạn,
ngoại trừ trường hợp được mô tả trong mục "Thông báo đẩy" bên dưới:

- **Dữ liệu client Liên Minh** (sảnh chờ, chọn tướng, bạn bè, trò chuyện, thông tin trận đấu) được đọc từ
  client Liên Minh trên máy tính của bạn và hiển thị trên điện thoại. Ứng dụng điện thoại không lưu trữ dữ liệu này quá mức
  cần thiết để hiển thị.
- **Khóa truy cập:** việc ghép nối tạo ra một khóa truy cập ngẫu nhiên được lưu trên máy tính của bạn (`.kumanda_key`)
  và trên điện thoại, để chỉ các thiết bị đã ghép nối mới có thể điều khiển ứng dụng máy tính.
- **Cài đặt** như ngôn ngữ, địa chỉ máy tính và các thiết lập sẵn của chế độ tự động được lưu cục bộ
  trên điện thoại hoặc máy tính của bạn.
- **Nhật ký gỡ lỗi tùy chọn** (nếu có) chỉ được ghi vào thư mục dữ liệu Kumanda trên máy tính của bạn và
  không bao giờ được tải lên.

## Kết nối Internet do ứng dụng máy tính thực hiện

Ứng dụng máy tính gửi một vài yêu cầu đến các máy chủ công khai. Không yêu cầu nào chứa Riot ID, dữ liệu trò chơi,
khóa truy cập hay bất kỳ dữ liệu cá nhân nào khác của bạn; giống như mọi yêu cầu web, chúng để lộ địa chỉ IP của bạn cho
máy chủ mà bạn kết nối tới:

- **Cập nhật:** ứng dụng đóng gói kiểm tra GitHub (`api.github.com`) để tìm phiên bản Kumanda mới hơn khi khởi động
  và mỗi 2 giờ, rồi tải xuống từ GitHub. Chạy từ mã nguồn hoặc đặt
  `KUMANDA_NO_UPDATE=1` sẽ tắt tính năng này.
- **Tên chế độ chơi:** bản dịch chính thức của tên các chế độ chơi được tải xuống từ CommunityDragon
  (`raw.communitydragon.org`), một bản sao công khai của dữ liệu trò chơi Liên Minh Huyền Thoại, theo ngôn ngữ
  của điện thoại.

Ứng dụng điện thoại và giao diện web chỉ kết nối với máy tính của chính bạn; phông chữ được đóng gói sẵn và hình ảnh trò chơi
lấy từ máy tính của bạn. Ngoại lệ duy nhất là chế độ demo của ứng dụng điện thoại, chế độ này tải
hình ảnh tướng và biểu tượng từ CommunityDragon.

## Quyền truy cập

- **Máy ảnh:** chỉ dùng để quét mã QR ghép nối do ứng dụng máy tính hiển thị. Không có ảnh hay video nào được
  chụp, lưu trữ hoặc gửi đi.
- **Mạng cục bộ:** dùng để tìm và kết nối với ứng dụng máy tính Kumanda trong mạng của chính bạn.
- **Thông báo (tùy chọn):** dùng để báo cho bạn khi tìm thấy trận hoặc khi đến lượt bạn
  chọn hoặc cấm tướng. Bạn có thể từ chối hoặc thu hồi quyền này bất cứ lúc nào.

## Thông báo đẩy (tùy chọn, iPhone)

Nếu bạn bật thông báo trên iPhone, ứng dụng sẽ đăng ký một mã thông báo đẩy của Apple với ứng dụng máy tính **của chính bạn**.
Mã này chỉ được lưu trên máy tính của bạn (trong thư mục dữ liệu Kumanda). Thông báo
được gửi từ máy tính của bạn qua dịch vụ Apple Push Notification service (APNs), sử dụng khóa APNs do
**bạn** cung cấp. Nhà phát triển không có quyền truy cập vào mã này hay các thông báo. Trên Android,
thông báo do chính ứng dụng tạo ra; không sử dụng dịch vụ đẩy nào. Khi thông báo
được bật, một dịch vụ chạy nền giữ kết nối tới máy tính của chính bạn để ứng dụng có thể nhận biết
khi tìm thấy trận hoặc đến lượt bạn; dịch vụ này chỉ kết nối với máy tính của bạn.

## Bên thứ ba

Kumanda không tích hợp SDK phân tích, quảng cáo hay theo dõi của bên thứ ba. Kumanda chỉ giao tiếp
với client Liên Minh trên máy tính của bạn, Live Client Data API cục bộ của trò chơi, GitHub và
CommunityDragon (xem mục "Kết nối Internet" ở trên), và (chỉ khi bạn tự cấu hình) Apple APNs. Việc bạn sử dụng Liên Minh Huyền Thoại tuân theo các điều khoản
và chính sách quyền riêng tư riêng của Riot Games.

## Trẻ em

Kumanda không cố ý thu thập bất kỳ dữ liệu nào từ bất kỳ ai, kể cả trẻ em.

## Thay đổi

Nếu chính sách này thay đổi, phiên bản cập nhật sẽ được công bố tại địa chỉ này với ngày có hiệu lực
mới.

## Liên hệ

Câu hỏi hoặc yêu cầu: mở một issue tại
<https://github.com/duhanayan/kumanda-server/issues>. Phiên bản hiện hành của chính sách này có tại
<https://kumanda.site/privacy.html>.

*Kumanda không được Riot Games xác nhận và không phản ánh quan điểm hay ý kiến của Riot Games hoặc
bất kỳ ai tham gia chính thức vào việc sản xuất hay quản lý các tài sản của Riot Games. Riot Games và tất cả
các tài sản liên quan là nhãn hiệu hoặc nhãn hiệu đã đăng ký của Riot Games, Inc.*
