# TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM (SRS)
## HỆ THỐNG QUẢN LÝ CHUỖI PHÒNG HÁT KARAOKE (K-POS)

---

### 1. GIỚI THIỆU CHUNG (INTRODUCTION)

#### 1.1. Bối cảnh dự án
Trong ngành dịch vụ giải trí, đặc biệt là kinh doanh phòng hát Karaoke, việc quản lý thủ công thường dẫn đến nhiều sai sót như: nhầm lẫn trạng thái phòng, tính sai tiền giờ theo các khung giờ khác nhau, thất thoát nguyên vật liệu (đồ ăn, thức uống) và chậm trễ trong khâu thanh toán. 

Hệ thống **K-POS (Karaoke Point of Sale & Booking System)** được thiết kế để số hóa toàn bộ quy trình vận hành từ khâu đặt phòng trực tuyến của khách hàng, quản lý bán hàng tại quầy của nhân viên, đến kiểm soát kho hàng và phân tích doanh thu của cấp quản lý. Hệ thống hỗ trợ mô hình chuỗi nhiều chi nhánh, quản lý tập trung trên nền tảng Cloud.

#### 1.2. Phạm vi hệ thống
K-POS tập trung giải quyết các bài toán nghiệp vụ tại các chi nhánh Karaoke bao gồm:
* Quản lý trạng thái phòng thời gian thực (Trống, Đang dọn dẹp, Đang hát, Đã đặt trước).
* Tự động tính tiền giờ dựa trên loại phòng, ngày thường/cuối tuần và khung giờ vàng (Happy Hour/Peak Hour).
* Gọi dịch vụ (Food & Beverage - F&B) tại phòng qua ứng dụng POS cầm tay của nhân viên.
* Kiểm soát kho hàng (nhập, xuất, tồn kho nguyên vật liệu).
* Thanh toán đa phương thức (Tiền mặt, Chuyển khoản, Cổng thanh toán Momo/VNPAY).
* Báo cáo và thống kê doanh thu theo thời gian thực.

#### 1.3. Các đối tượng người dùng (Actors)
Hệ thống K-POS bao gồm 3 tác nhân chính tương tác trực tiếp:
1. **Khách hàng (Customer)**: Đối tượng sử dụng hệ thống Client (Mobile Web/App) để tìm kiếm phòng trống, đặt phòng trước, xem thực đơn và theo dõi hóa đơn tạm tính của mình.
2. **Nhân viên / Thu ngân (Staff/Receptionist)**: Đối tượng sử dụng thiết bị POS tại quầy hoặc máy tính bảng cầm tay để quản lý check-in/check-out, nhận yêu cầu gọi đồ ăn uống của khách, chuyển phòng và thực hiện thủ tục thanh toán.
3. **Quản lý chi nhánh (Manager)**: Đối tượng sử dụng trang Web Admin để thiết lập cấu hình hệ thống (giá phòng, danh mục dịch vụ), quản lý kho hàng, phê duyệt ca làm việc và xem báo cáo doanh thu chi tiết.

---

### 2. CÁC PHÂN HỆ CỐT LÕI (SYSTEM MODULES)

Hệ thống được chia làm 3 phân hệ chính tương tác chặt chẽ với nhau:

```
+---------------------------------------------------------------------------------+
|                                 HỆ THỐNG K-POS                                  |
+------------------------+------------------------+-------------------------------+
|   1. ĐẶT PHÒNG & QUẢN  |   2. BÁN HÀNG & DỊCH VỤ|  3. QUẢN LÝ KHO & BÁO CÁO     |
|   LÝ PHÒNG (BOOKING)   |       (POS & BILLING)  |     (INVENTORY & ANALYTICS)   |
| - Kiểm tra trạng thái  | - Gọi đồ ăn, thức uống | - Nhập/Xuất/Kiểm kê kho       |
| - Đặt phòng trước      | - Tự động tính tiền giờ| - Thống kê doanh thu ca/ngày  |
| - Check-in/Check-out   | - Áp dụng giá động     | - Báo cáo hiệu suất sử dụng   |
| - Đổi/Ghép phòng       | - Thanh toán & Hóa đơn | - Quản lý danh mục & giá cả   |
+------------------------+------------------------+-------------------------------+
```

#### 2.1. Phân hệ Đặt phòng & Quản lý Trạng thái Phòng (Room Booking & State Management)
* **Đặt phòng trước (Online Booking)**: Khách hàng chọn chi nhánh, loại phòng (VIP/Thường), ngày giờ và đặt cọc (nếu có). Hệ thống tự động kiểm tra tính khả dụng của phòng để tránh trùng lịch (Double Booking).
* **Quản lý trạng thái phòng tại quầy**: Nhân viên tiếp đón khách, xác nhận thông tin đặt phòng, thực hiện Check-in để chuyển trạng thái phòng từ "Trống" hoặc "Đã đặt trước" sang "Đang hoạt động". Khi khách ra về, phòng chuyển sang trạng thái "Đang dọn dẹp" trước khi trở lại trạng thái "Trống".
* **Đổi phòng (Room Transfer)**: Cho phép chuyển toàn bộ thông tin giờ hát và dịch vụ đã gọi từ phòng này sang phòng khác khi khách có yêu cầu.

#### 2.2. Phân hệ Bán hàng & Dịch vụ (POS & Billing)
* **Đặt dịch vụ (Order Entry)**: Nhân viên dùng tablet chọn phòng và thêm các mặt hàng F&B (bia, nước ngọt, hoa quả...) vào hóa đơn của phòng đó. Hệ thống ghi nhận thời gian gọi và gửi thông tin xuống nhà bếp/quầy bar.
* **Tính tiền giờ tự động (Automated Room Billing)**: Hệ thống tự động tính toán thời gian từ lúc Check-in đến Check-out. Tiền phòng được tính lũy tiến theo công thức cấu hình sẵn trong bảng giá (ví dụ: block 15 phút, giá thay đổi khi chuyển giao giữa khung giờ thường và khung giờ cao điểm).
* **Thanh toán (Payment)**: Tổng hợp tiền giờ + tiền dịch vụ + thuế + phí dịch vụ - giảm giá (nếu có). In hóa đơn tạm tính và hóa đơn tài chính. Gửi yêu cầu thanh toán sang cổng thanh toán điện tử nếu khách muốn quét mã QR.

#### 2.3. Phân hệ Báo cáo Doanh thu & Quản lý Kho (Inventory & Analytics)
* **Quản lý kho hàng**: Cập nhật số lượng tồn kho nguyên vật liệu. Tự động trừ tồn kho (từ kho chi nhánh) ngay khi hóa đơn dịch vụ được xác nhận thanh toán thành công. Cảnh báo khi lượng tồn kho xuống dưới mức tối thiểu.
* **Báo cáo doanh thu**: Cung cấp các biểu đồ doanh thu theo ngày, tháng, năm, theo chi nhánh hoặc theo loại phòng. Thống kê các mặt hàng F&B bán chạy nhất.
* **Quản lý cấu hình**: Thiết lập danh mục phòng, danh mục dịch vụ, và bảng giá phòng theo thời gian (Room Rates).

---

### 3. YÊU CẦU CHỨC NĂNG & USER STORIES (FUNCTIONAL REQUIREMENTS)

#### 3.1. Phân tích tác nhân (Actors Analysis)
* **Khách hàng**: Cần sự tiện lợi, nhanh chóng khi tìm phòng và đặt phòng, sự minh bạch trong thanh toán.
* **Nhân viên**: Cần thao tác nhanh trên màn hình cảm ứng POS để tránh ùn ứ tại quầy tiếp tân, ghi nhận chính xác dịch vụ khách gọi.
* **Quản lý**: Cần số liệu chính xác để kiểm soát thất thoát vật tư, đánh giá hiệu quả kinh doanh của chi nhánh.

#### 3.2. Danh sách User Stories chi tiết

##### Tác nhân: Khách hàng (Customer)
* **US01: Đặt phòng trực tuyến trước**
  * *Nội dung*: Là một Khách hàng, tôi muốn đặt phòng hát Karaoke trực tuyến qua Mobile Web để đảm bảo có phòng trống phù hợp khi tôi và bạn bè đến quán.
  * *Tiêu chí chấp nhận (Acceptance Criteria)*:
    * Hệ thống hiển thị danh sách phòng trống thực tế theo thời gian và chi nhánh được chọn.
    * Cho phép chọn loại phòng (VIP/Thường), sức chứa và khung giờ bắt đầu.
    * Yêu cầu khách hàng nhập thông tin liên hệ (Tên, SĐT) và thanh toán đặt cọc 100,000 VND (qua Momo/VNPAY) nếu chọn phòng VIP vào giờ cao điểm.
    * Gửi mã xác nhận đặt phòng (QR Code/SMS) ngay sau khi đặt phòng thành công.
* **US02: Tra cứu Menu & Giá dịch vụ**
  * *Nội dung*: Là một Khách hàng, tôi muốn xem menu món ăn và đồ uống cùng bảng giá phòng trên ứng dụng để tham khảo trước chi phí.
  * *Tiêu chí chấp nhận*:
    * Menu hiển thị rõ hình ảnh, mô tả sản phẩm và giá tiền của từng mặt hàng F&B.
    * Bảng giá phòng hiển thị rõ giá của từng loại phòng (VIP/Thường) tương ứng với các khung giờ (Giờ thường, Giờ vàng).
* **US03: Xem hóa đơn tạm tính trong phòng**
  * *Nội dung*: Là một Khách hàng đang hát tại phòng, tôi muốn quét mã QR dán tại bàn để xem hóa đơn tạm tính hiện tại của phòng mình.
  * *Tiêu chí chấp nhận*:
    * Hiển thị chi tiết thời gian hát đã qua và tiền giờ tạm tính tương ứng.
    * Hiển thị danh sách các món ăn, đồ uống đã gọi kèm số lượng và thành tiền.
    * Tổng số tiền tạm tính được cập nhật theo thời gian thực (mỗi khi có dịch vụ mới được mang vào).

##### Tác nhân: Nhân viên / Thu ngân (Staff/Receptionist)
* **US04: Check-in cho khách tại quầy**
  * *Nội dung*: Là một Nhân viên tiếp tân, tôi muốn thực hiện check-in cho khách hàng khi họ đến quán để hệ thống bắt đầu tính giờ hát.
  * *Tiêu chí chấp nhận*:
    * Tìm kiếm được đơn đặt trước của khách qua SĐT hoặc mã QR đặt phòng.
    * Gán khách vào phòng vật lý cụ thể đang ở trạng thái "Trống".
    * Ghi nhận chính xác thời gian bắt đầu (CheckInTime) của phòng xuống cơ sở dữ liệu.
    * Trạng thái phòng chuyển từ "Trống" hoặc "Đã đặt trước" sang "Đang hoạt động" (Occupied).
* **US05: Ghi nhận dịch vụ gọi thêm (POS Order)**
  * *Nội dung*: Là một Nhân viên phục vụ, tôi muốn gọi thêm đồ ăn/đồ uống cho phòng hát từ máy tính bảng cầm tay của mình để phục vụ khách nhanh chóng.
  * *Tiêu chí chấp nhận*:
    * Chọn đúng số phòng đang hát từ danh sách trực quan.
    * Chọn mặt hàng từ menu số và nhập số lượng.
    * Hệ thống kiểm tra số lượng tồn kho của mặt hàng; nếu hết hàng thì cảnh báo và không cho đặt.
    * Gửi thông tin order xuống bộ phận bếp/bar và tự động thêm dịch vụ vào hóa đơn tạm tính của phòng.
* **US06: Thanh toán hóa đơn và Check-out**
  * *Nội dung*: Là một Thu ngân, tôi muốn thực hiện check-out và in hóa đơn thanh toán cho khách để thu tiền trước khi họ ra về.
  * *Tiêu chí chấp nhận*:
    * Ghi nhận thời gian kết thúc (CheckOutTime) và tự động tính tổng số tiền giờ hát dựa trên bảng giá.
    * Tổng hợp tiền phòng và tiền dịch vụ F&B thành hóa đơn hoàn chỉnh.
    * Cho phép áp dụng mã giảm giá (Discount) hoặc giảm trừ tiền cọc trước đó.
    * Sau khi thu ngân xác nhận đã nhận tiền (tiền mặt) hoặc hệ thống nhận tín hiệu thanh toán thành công (chuyển khoản/QR), hóa đơn chuyển sang trạng thái "Đã thanh toán" (Paid), đồng thời trạng thái phòng chuyển sang "Đang dọn dẹp" (Cleaning).

##### Tác nhân: Quản lý chi nhánh (Manager)
* **US07: Quản lý Bảng giá phòng theo khung giờ**
  * *Nội dung*: Là một Quản lý chi nhánh, tôi muốn thiết lập các mức giá phòng khác nhau cho ngày thường, ngày cuối tuần và giờ cao điểm để tối ưu hóa doanh thu.
  * *Tiêu chí chấp nhận*:
    * Cho phép thiết lập giá phòng theo Loại phòng (VIP, Thường).
    * Thiết lập khung giờ vàng (ví dụ: từ 18:00 đến 23:00 hàng ngày) với mức giá tăng x% hoặc cộng thêm một khoảng tiền cố định.
    * Thiết lập giá riêng cho các ngày Thứ 7, Chủ Nhật và các ngày lễ.
* **US08: Quản lý và kiểm kê kho hàng**
  * *Nội dung*: Là một Quản lý chi nhánh, tôi muốn cập nhật số lượng nhập kho dịch vụ và theo dõi lượng tồn kho thực tế để tránh thất thoát đồ uống/đồ ăn.
  * *Tiêu chí chấp nhận*:
    * Cho phép tạo phiếu nhập kho với các thông tin: Nhà cung cấp, số lượng nhập, đơn giá nhập.
    * Hiển thị danh sách cảnh báo các mặt hàng sắp hết trong kho (tồn dưới mức định mức).
    * Hỗ trợ đối chiếu số lượng tồn kho hệ thống (sau khi trừ tự động qua các hóa đơn bán ra) với số lượng kiểm kê thực tế tại quầy.
* **US09: Xem Báo cáo doanh thu thời gian thực**
  * *Nội dung*: Là một Quản lý chi nhánh, tôi muốn xem biểu đồ phân tích doanh thu của quán theo ngày/tháng và cơ cấu doanh thu để đưa ra quyết định kinh doanh.
  * *Tiêu chí chấp nhận*:
    * Hiển thị tổng doanh thu trong ngày, số lượt phòng đã phục vụ, công suất sử dụng phòng trung bình.
    * Biểu đồ tròn thể hiện tỷ trọng doanh thu giữa: Tiền giờ hát và Tiền dịch vụ F&B.
    * Cho phép lọc dữ liệu doanh thu theo khoảng thời gian tùy chọn và xuất file Excel báo cáo.

---

### 4. SƠ ĐỒ THIẾT KẾ HỆ THỐNG (SYSTEM DIAGRAMS)

#### 4.1. Sơ đồ Use Case (Use Case Diagram)
Sơ đồ dưới đây mô tả các mối liên kết giữa 3 tác nhân (Customer, Staff, Manager) và các chức năng cốt lõi của hệ thống K-POS.

![Use Case Diagram](images/use_case_diagram.png)

#### 4.2. Sơ đồ Thực thể - Mối quan hệ (ERD - Entity Relationship Diagram)
Cơ sở dữ liệu được thiết kế chuẩn hóa để lưu trữ đầy đủ thông tin đặt phòng, hóa đơn, dịch vụ đi kèm, bảng giá động và lịch sử tồn kho.

![Erd Diagram](images/erd_diagram.png)

#### 4.3. Sơ đồ Tuần tự (Sequence Diagram) - Luồng Thanh toán & Trả phòng (Check-out)
Sơ đồ thể hiện quy trình tương tác đa bên khi nhân viên phục vụ thực hiện thao tác check-out và thanh toán hóa đơn cho khách hàng.

![Sequence Diagram](images/sequence_diagram.png)

---

### 5. THIẾT KẾ CƠ SỞ DỮ LIỆU CHI TIẾT (DATABASE DESIGN)

#### Bảng: `ROOM_CATEGORY` (Danh mục loại phòng)
*Lưu trữ thông tin cấu hình các loại phòng như VIP, Thường.*

| Tên trường | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `category_id` | INT | PK, AUTO_INCREMENT | Mã định danh loại phòng |
| `category_name` | VARCHAR(50) | NOT NULL, UNIQUE | Tên loại phòng (VIP, Normal) |
| `base_price_per_hour`| DECIMAL(10,2) | NOT NULL | Giá giờ hát cơ bản (VND/giờ) |
| `description` | VARCHAR(255) | NULL | Mô tả thêm về tiện ích phòng |

#### Bảng: `ROOM` (Thông tin phòng hát)
*Quản lý danh sách các phòng vật lý tại chi nhánh.*

| Tên trường | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `room_id` | INT | PK, AUTO_INCREMENT | Mã định danh phòng |
| `room_number` | VARCHAR(10) | NOT NULL, UNIQUE | Số phòng (Ví dụ: 101, 204) |
| `category_id` | INT | FK -> `ROOM_CATEGORY` | Loại phòng liên kết |
| `status` | VARCHAR(20) | NOT NULL, DEFAULT 'Empty'| Trạng thái: Empty, Cleaning, Occupied, Booked |
| `capacity` | INT | NOT NULL | Sức chứa tối đa (người) |

#### Bảng: `ROOM_RATE` (Bảng cấu hình giá động theo giờ)
*Cấu hình giá phòng thay đổi theo thời gian thực tế.*

| Tên trường | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `rate_id` | INT | PK, AUTO_INCREMENT | Mã định danh cấu hình giá |
| `category_id` | INT | FK -> `ROOM_CATEGORY` | Loại phòng áp dụng |
| `day_of_week` | VARCHAR(15) | NOT NULL | Ngày áp dụng: WEEKDAY, WEEKEND, HOLIDAY |
| `start_hour` | TIME | NOT NULL | Giờ bắt đầu áp dụng khung giá |
| `end_hour` | TIME | NOT NULL | Giờ kết thúc áp dụng khung giá |
| `price_per_hour` | DECIMAL(10,2) | NOT NULL | Đơn giá giờ hát áp dụng trong khung này |

#### Bảng: `INVOICE` (Hóa đơn thanh toán)
*Lưu giữ thông tin giao dịch cuối cùng và tính toán tiền giờ hát thực tế.*

| Tên trường | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `invoice_id` | INT | PK, AUTO_INCREMENT | Mã hóa đơn |
| `booking_id` | INT | FK -> `BOOKING`, NULLABLE | Liên kết đơn đặt trước nếu có |
| `room_id` | INT | FK -> `ROOM` | Phòng hát thực tế sử dụng |
| `cashier_id` | INT | FK -> `EMPLOYEE` | Nhân viên thực hiện thu tiền |
| `check_in_time` | DATETIME | NOT NULL | Thời gian khách bắt đầu hát |
| `check_out_time` | DATETIME | NULLABLE | Thời gian khách bấm thanh toán |
| `time_amount` | DECIMAL(12,2) | NOT NULL, DEFAULT 0 | Tổng tiền giờ hát sau khi tính giá động |
| `service_amount` | DECIMAL(12,2) | NOT NULL, DEFAULT 0 | Tổng tiền các món F&B đã dùng |
| `tax_rate` | DECIMAL(5,2) | NOT NULL, DEFAULT 8.00 | Thuế suất giá trị gia tăng (%) |
| `discount_amount` | DECIMAL(12,2) | NOT NULL, DEFAULT 0 | Số tiền được giảm giá (Mã giảm giá/Khuyến mãi) |
| `deposit_deducted`| DECIMAL(12,2) | NOT NULL, DEFAULT 0 | Tiền đặt cọc được trừ vào hóa đơn |
| `total_amount` | DECIMAL(12,2) | NOT NULL, DEFAULT 0 | Tổng tiền thực tế cần thanh toán |
| `payment_method` | VARCHAR(20) | NULLABLE | Phương thức: CASH, BANK_TRANSFER, WALLET |
| `status` | VARCHAR(15) | NOT NULL, DEFAULT 'UNPAID'| Trạng thái hóa đơn: UNPAID, PAID |

#### Bảng: `SERVICE_ITEM` (Danh mục mặt hàng F&B)
*Quản lý thông tin hàng hóa, đơn giá và số lượng tồn kho.*

| Tên trường | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `item_id` | INT | PK, AUTO_INCREMENT | Mã mặt hàng |
| `category_id` | INT | FK -> `SERVICE_CATEGORY`| Danh mục (Đồ ăn, Thức uống, Dịch vụ khác) |
| `name` | VARCHAR(100) | NOT NULL | Tên sản phẩm (Bia Tiger, Đĩa trái cây...) |
| `price` | DECIMAL(10,2) | NOT NULL | Đơn giá bán cho khách |
| `stock_quantity` | INT | NOT NULL, DEFAULT 0 | Số lượng tồn kho thực tế hiện tại |
| `unit` | VARCHAR(20) | NOT NULL | Đơn vị tính (Lon, Chai, Đĩa, Khăn) |

#### Bảng: `INVOICE_DETAIL` (Chi tiết gọi dịch vụ kèm hóa đơn)
*Lưu vết từng lần gọi món của phòng.*

| Tên trường | Kiểu dữ liệu | Ràng buộc | Mô tả |
| :--- | :--- | :--- | :--- |
| `detail_id` | INT | PK, AUTO_INCREMENT | Mã chi tiết |
| `invoice_id` | INT | FK -> `INVOICE` | Hóa đơn liên kết |
| `item_id` | INT | FK -> `SERVICE_ITEM` | Mặt hàng F&B được gọi |
| `quantity` | INT | NOT NULL | Số lượng sản phẩm khách dùng |
| `unit_price` | DECIMAL(10,2) | NOT NULL | Giá bán tại thời điểm gọi món |
| `amount` | DECIMAL(12,2) | NOT NULL | Thành tiền (`quantity` * `unit_price`) |
| `ordered_time` | DATETIME | NOT NULL | Thời gian nhân viên bấm order trên hệ thống |

---

### 6. ĐẶC TẢ GIAO DIỆN LẬP TRÌNH ỨNG DỤNG (API SPECIFICATIONS)

#### 6.1. API 1: Lấy trạng thái phòng thời gian thực
* **Endpoint**: `GET /api/v1/rooms/status`
* **Mô tả**: Trả về danh sách tất cả các phòng vật lý kèm trạng thái hiện tại (Trống, Đang hát, Đang dọn dẹp, Đã đặt) để hiển thị trực quan lên sơ đồ phòng tại quầy POS.
* **Request Header**:
  ```http
  Authorization: Bearer <JWT_TOKEN>
  ```
* **Request Params**: Không có.
* **Response Body (200 OK - Thành công)**:
  ```json
  {
    "status": "success",
    "timestamp": "2026-07-17T07:30:00Z",
    "data": [
      {
        "room_id": 101,
        "room_number": "101",
        "category": "VIP",
        "capacity": 15,
        "status": "Occupied",
        "current_session": {
          "invoice_id": 4509,
          "check_in_time": "2026-07-17T06:15:00Z",
          "elapsed_minutes": 75
        }
      },
      {
        "room_id": 102,
        "room_number": "102",
        "category": "Normal",
        "capacity": 8,
        "status": "Empty",
        "current_session": null
      }
    ]
  }
  ```

#### 6.2. API 2: Tạo mới đơn đặt phòng (Đặt trước)
* **Endpoint**: `POST /api/v1/bookings`
* **Mô tả**: Hỗ trợ khách hàng đặt phòng trực tuyến hoặc nhân viên đặt giữ chỗ cho khách qua điện thoại.
* **Request Header**:
  ```http
  Content-Type: application/json
  Authorization: Bearer <JWT_TOKEN>
  ```
* **Request Body (JSON)**:
  ```json
  {
    "customer_id": 882,
    "room_id": 101,
    "expected_start_time": "2026-07-17T19:00:00Z",
    "expected_end_time": "2026-07-17T21:00:00Z",
    "deposit_amount": 100000.00
  }
  ```
* **Response Body (201 Created - Tạo thành công)**:
  ```json
  {
    "status": "success",
    "message": "Booking created successfully",
    "data": {
      "booking_id": 9904,
      "room_number": "101",
      "expected_start_time": "2026-07-17T19:00:00Z",
      "status": "CONFIRMED",
      "qr_code_token": "BK-9904-XYZ"
    }
  }
  ```
* **Response Body (400 Bad Request - Trùng lịch đặt phòng)**:
  ```json
  {
    "status": "fail",
    "error_code": "ROOM_DOUBLE_BOOKED",
    "message": "Phòng được chọn đã có lịch đặt trùng vào khoảng thời gian yêu cầu."
  }
  ```

#### 6.3. API 3: Yêu cầu Thanh toán và Xuất hóa đơn (Check-out)
* **Endpoint**: `POST /api/v1/checkout/pay`
* **Mô tả**: Cập nhật phương thức thanh toán, hoàn tất hóa đơn và giải phóng trạng thái phòng.
* **Request Header**:
  ```http
  Content-Type: application/json
  Authorization: Bearer <JWT_TOKEN>
  ```
* **Request Body (JSON)**:
  ```json
  {
    "invoice_id": 4509,
    "payment_method": "WALLET",
    "discount_amount": 50000.00,
    "cashier_id": 12
  }
  ```
* **Response Body (200 OK - Thanh toán thành công)**:
  ```json
  {
    "status": "success",
    "message": "Hóa đơn đã được thanh toán thành công",
    "data": {
      "invoice_id": 4509,
      "total_amount": 780000.00,
      "payment_status": "PAID",
      "check_out_time": "2026-07-17T07:35:12Z",
      "updated_room_status": "Cleaning"
    }
  }
  ```

---

### 7. YÊU CẦU PHI CHỨC NĂNG (NON-FUNCTIONAL REQUIREMENTS)

#### 7.1. Hiệu năng & Khả năng mở rộng (Performance & Scalability)
* **Thời gian phản hồi (Response Time)**: Tốc độ truy vấn API kiểm tra trạng thái phòng phải dưới 200ms để đảm bảo trải nghiệm mượt mà cho thu ngân.
* **Khả năng chịu tải (Throughput)**: Hệ thống hoạt động ổn định khi có tối thiểu 200 kết nối đồng thời từ các thiết bị POS cầm tay của toàn hệ thống chi nhánh trong khung giờ cao điểm tối cuối tuần.

#### 7.2. Bảo mật & Phân quyền (Security)
* **Xác thực và phân quyền**: Sử dụng chuẩn JWT (JSON Web Token) để xác thực các yêu cầu API.
* **Phân quyền người dùng (RBAC)**:
  * Nhân viên (Staff): Chỉ có quyền xem sơ đồ phòng, đặt dịch vụ cho phòng mình phụ trách, yêu cầu thanh toán (không có quyền cấu hình giá phòng hoặc xem doanh thu chi nhánh).
  * Quản lý (Manager): Có toàn quyền xem báo cáo, chỉnh sửa cấu hình giá phòng và quản lý tồn kho nguyên vật liệu.

#### 7.3. Ràng buộc đồng thời và Xử lý tranh chấp phòng (Concurrency & Double-Booking Prevention)
* **Bài toán trùng lặp**: Khi có nhiều khách hàng cùng truy cập đặt một phòng vật lý duy nhất vào cùng một khung giờ trên ứng dụng trực tuyến.
* **Giải pháp kỹ thuật**:
  1. Sử dụng kỹ thuật khóa bi quan (**Pessimistic Locking - SELECT FOR UPDATE**) tại tầng Cơ sở dữ liệu khi bắt đầu tạo bản ghi trong bảng `BOOKING` cho khung giờ cụ thể.
  2. Bổ sung Ràng buộc Unique phức hợp (Unique Composite Constraint) kết hợp với Trigger kiểm tra chồng chéo khung giờ (Time-overlap Overlap Check) trước khi ghi dữ liệu.
  3. Cấp một phiên đặt phòng tạm giữ chỗ (Session Lock) thời hạn 5 phút trong Redis. Nếu quá 5 phút khách hàng chưa hoàn tất thanh toán cọc, Redis Key hết hạn và phòng được giải phóng cho khách hàng khác.
