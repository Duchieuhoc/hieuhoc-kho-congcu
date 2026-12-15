// MẪU ĐỀ CHUNG (THCS) — dữ liệu minh họa cho build_dekt.js (nhận biết cấp).
// Vật Lí KHTN 6 · chủ đề Các phép đo · đề 45 phút · minh họa khung THCS (8/2/2/3).
const fs = require("fs"), path = require("path"), os = require("os");
const H = require(path.join(os.homedir(), "kho", "build_dekt.js")).H;
// Lời giải nhiều ý a)/b)/c): mỗi ý một dòng CĂN ĐỀU (HP Điều 14) → dựng Paragraph justify
//   rồi đưa vào cacBuoc (loiGiai giữ nguyên các Paragraph dựng sẵn, không gộp dòng).
const LG = (...dong) => ({ cacBuoc: dong.map(t => H.para([H.run(t, { size: H.SZ_CONTENT })], { before: 0, after: 0, justify: true })) });

module.exports = {
  ma: "VL6_CH01", cap: "THCS", bo: "A", thoiLuong: 45,
  tenDe: "Đề kiểm tra cuối học kì I - 45 phút - Đề A",

  phanI: [
    { mucDo:"NB", cauHoi:"Đơn vị đo chiều dài trong hệ đo lường quốc tế (SI) là", dapAn:["mét.","gam.","giây.","lít."], da:"A" },
    { mucDo:"NB", cauHoi:"Dụng cụ nào sau đây dùng để đo khối lượng?", dapAn:["Thước.","Cân.","Nhiệt kế.","Đồng hồ."], da:"B" },
    { mucDo:"TH", cauHoi:"Khi dùng thước đo chiều dài, thao tác nào sau đây là SAI?", dapAn:["Đặt thước dọc theo vật cần đo.","Đặt vạch số 0 trùng một đầu của vật.","Đặt thước nằm nghiêng so với vật.","Đặt mắt vuông góc với vạch chia khi đọc."], da:"C" },
    { mucDo:"TH", cauHoi:"Nước đá đang tan có nhiệt độ theo thang Celsius là", dapAn:["100 °C.","37 °C.","32 °C.","0 °C."], da:"D" },
    { mucDo:"TH", cauHoi:"Chiều dài 1,5 m bằng", dapAn:["15 cm.","150 cm.","1500 cm.","0,15 cm."], da:"B" },
    { mucDo:"VD", cauHoi:"Nhiệt kế chất lỏng thông thường hoạt động dựa trên hiện tượng nào?", dapAn:["Sự nở vì nhiệt của chất lỏng.","Sự bay hơi của chất lỏng.","Sự đông đặc của chất lỏng.","Sự nóng chảy của chất rắn."], da:"A" },
    { mucDo:"VD", cauHoi:"Để đo thời gian chạy 60 m của một học sinh, nên dùng dụng cụ nào?", dapAn:["Đồng hồ treo tường.","Đồng hồ cát.","Tờ lịch.","Đồng hồ bấm giây."], da:"D" },
    { mucDo:"VDC", cauHoi:"Một vật có khối lượng 8 lạng. Khối lượng đó bằng", dapAn:["8 kg.","80 kg.","0,8 kg.","0,08 kg."], da:"C" },
  ],

  phanII: [
    { mucDo:["NB","TH","VD","VDC"], moTa:"Khi nói về đo chiều dài và dụng cụ đo chiều dài:",
      menhDe:[
        { menhDe:"Đơn vị đo chiều dài hợp pháp của nước ta là mét (m).", dung:true },
        { menhDe:"Thước cuộn thường được dùng để đo những độ dài lớn như chiều dài lớp học.", dung:true },
        { menhDe:"Một thước có GHĐ 30 cm và ĐCNN 1 mm thì đọc được kết quả tới 0,1 cm.", dung:true },
        { menhDe:"Nên chọn thước có GHĐ nhỏ hơn độ dài cần đo rồi đo nhiều lần cộng lại cho chính xác.", dung:false },
      ] },
    { mucDo:["NB","TH","VD","VDC"], moTa:"Khi nói về nhiệt độ và nhiệt kế:",
      menhDe:[
        { menhDe:"Nhiệt độ cho biết mức độ nóng, lạnh của một vật.", dung:true },
        { menhDe:"Trong thang Celsius, ở áp suất thường nước sôi ở 100 °C.", dung:true },
        { menhDe:"Nhiệt độ 37 °C tương ứng với 98,6 °F.", dung:true },
        { menhDe:"Nhiệt kế y tế thủy ngân (GHĐ 42 °C) dùng được để đo nhiệt độ nước đang sôi.", dung:false },
      ] },
  ],

  phanIII: [
    { mucDo:"VD", cauHoi:"Đổi 2,5 giờ ra đơn vị giây.", dapAn:"9000 s" },
    { mucDo:"VDC", cauHoi:"Nhiệt độ 25 °C bằng bao nhiêu độ Fahrenheit (°F)?", dapAn:"77 °F" },
  ],

  phanIV: [
    { mucDo:"TH", diem:1.5,
      deBai:"Quan sát nhiệt kế ở hình bên (thang chia từ 0 °C đến 100 °C).",
      cacCau:["Xác định GHĐ của nhiệt kế.","Nhiệt kế này có đo được nhiệt độ cơ thể người (37 °C) không? Vì sao?"],
      hinhBenPhai:{ imageBuffer: fs.readFileSync(path.join(__dirname,"fig.png")), rongCm:3.2, chuThich:"Nhiệt kế" },
      loiGiaiND:LG("a) GHĐ của nhiệt kế là 100 °C (giá trị lớn nhất ghi trên thang).",
                     "b) Có. Vì 37 °C nằm trong khoảng từ 0 °C đến 100 °C (nhỏ hơn GHĐ).") },
    { mucDo:"VD", diem:1.5,
      deBai:"Bạn An đo được chiều dài một quyển sách là 24 cm, chiều rộng là 17 cm.",
      cacCau:["Đổi hai kết quả trên ra đơn vị milimét (mm).","Để đo chiều dài quyển sách này, nên chọn thước có GHĐ 20 cm hay 30 cm? Vì sao?"],
      loiGiaiND:LG("a) 24 cm = 240 mm; 17 cm = 170 mm.",
                     "b) Chọn thước GHĐ 30 cm, vì GHĐ phải lớn hơn hoặc bằng độ dài cần đo; 24 cm lớn hơn 20 cm nên thước GHĐ 20 cm không đo được trong một lần.") },
    { mucDo:"VDC", diem:2.0,
      deBai:"Để theo dõi một bệnh nhân, y tá dùng nhiệt kế y tế đo được nhiệt độ cơ thể là 38,5 °C.",
      cacCau:["Nhiệt kế hoạt động dựa trên hiện tượng vật lí nào?","Vì sao trước khi đo phải vẩy mạnh nhiệt kế y tế thủy ngân?","Đổi 38,5 °C sang thang Fahrenheit (°F)."],
      loiGiaiND:LG("a) Dựa trên sự nở vì nhiệt của chất lỏng (thủy ngân): khi nóng lên thủy ngân nở ra, dâng lên trong ống.",
                     "b) Nhiệt kế y tế có chỗ thắt nên thủy ngân không tự tụt; phải vẩy để cột thủy ngân tụt về dưới 35 °C, tránh kết quả lần trước còn lưu làm sai.",
                     "c) 38,5 × 1,8 + 32 = 101,3 °F.") },
  ],
};
