// ═══════════════════════════════════════════════════════════════════════════
// KHO 40l (2026-12-02): build_dekt.js — dựng ⑥ ĐỀ KIỂM TRA theo khung CẤP tương ứng
//   (HP Điều 28 · Phụ lục môn §8 · Instructions AI Soạn §8). THPT: KHUNG_THPT (28.2) · THCS: KHUNG_THCS.
//   Một nguồn dữ liệu đề → bản GV (đáp án + lời giải + bảng ma trận) và bản HS (đề sạch).
//   Xuất LUÔN qua cửa template (H.taoTaiLieuDeKT → H.xuatFile/kiemMay). Không tự Packer.
//   Dùng chung mọi môn, cả THCS lẫn THPT (khung đề không phụ thuộc môn, chỉ theo cấp).
//   40z (2026-12-15 · OB Vật Lí): +KHUNG_THCS + nhận biết cấp (capCuaDe) từ de.cap hoặc lớp trong mã;
//     +điểm Phần IV theo từng bài; cửa "≥1 bài có hình" MIỄN cho DS/XS (monCuaDe), ghi đè bằng de.canHinh.
// ───────────────────────────────────────────────────────────────────────────
// HAI CÁCH DÙNG
//
// (1) ENTRY MỖI ĐỀ (chuẩn QUY_UOC §8④ — mỗi đề một file, ghép chương bắt được):
//       // build_de90_A.js  (đặt cạnh fig/)
//       const path = require("path"), os = require("os");
//       const DK = require(path.join(os.homedir(), "kho", "build_dekt.js"));
//       const H  = DK.H;                       // template (cùng instance kho)
//       const DE = { ma: "VL10_CH02", chuong: "II", thoiLuong: 90, bo: "A",
//                    phanI: [...], phanII: [...], phanIII: [...], phanIV: [...] };
//       DK.chay(DE, module, { thuMuc: __dirname });
//     Chạy:  node build_de90_A.js [ban=GV|HS|CA] [thư_mục_ra]      (mặc định ban=CA = cả hai)
//     Khi gop_chuong/noi_tai_lieu `require` file này: tự dựng bản GV, không ghi file.
//
// (2) DÒNG LỆNH với file dữ liệu:
//       node build_dekt.js <de_data.js|.json> [A|B] [ban=GV|HS|CA] [thư_mục_ra]
//     de_data.js export MỘT đề, hoặc { A: đề, B: đề } (khi đó tham số A|B chọn bộ).
//
// TÊN FILE RA:  DEKT__<ma>__<thoiLuong><bo>__<GV|HS>.docx   (vd DEKT__VL10_CH02__90A__GV.docx)
//
// LƯỢC ĐỒ DỮ LIỆU ĐỀ
//   ma        "VL10_CH02"            (bắt buộc; ASCII) — lớp trong mã quyết CẤP nếu thiếu "cap"
//   cap       "THCS" | "THPT"        (tuỳ chọn — mặc định suy từ lớp trong mã: ≤9 THCS, ≥10 THPT)
//   chuong    "II"                   (bắt buộc nếu không tự đặt tenDe)
//   thoiLuong 45 | 90 ;  bo "A" | "B"
//   tenDe     (tuỳ chọn) — mặc định:  45 → "Đề kiểm tra 45 phút - Chương II - Đề A"
//                                     90 → "Đề kiểm tra cuối chương II - 90 phút - Đề A"
//             Tự đặt thì phải khớp thời lượng (kiểm tenDe ↔ phút).
//   phanI   [{ cauHoi, dapAn:[A,B,C,D], da:"A".."D", mucDo, thamChieu?, loiGiai? }]
//   phanII  [{ moTa, menhDe:[{menhDe, dung}×4], mucDo?:[4 mức a–d], coHinh?:[...H.hinhVe()], thamChieu?, loiGiai? }]
//   phanIII [{ cauHoi, dapAn, mucDo, thamChieu?, loiGiai? }]
//   phanIV  [{ deBai, cacCau?, mucDo, loiGiaiND, thamChieu?, coHinh?|hinhBenPhai? }]
//           (nhiều ý: dùng cacCau; bản HS KHÔNG in mức độ, nguồn, lời giải)
//   mucDo ∈ NB | TH | VD | VDC | NC.   loiGiai/loiGiaiND: như H.loiGiai (chuỗi, mảng, hoặc {cacBuoc, ketLuan}).
//
// KIỂM MA TRẬN (chặn = DỪNG, không xuất; cảnh báo = in ra, vẫn xuất)
//   CHẶN: số câu từng phần đúng khung theo CẤP (THPT 90': 12/3/4/2 · 45': 8/2/4/2 ·
//         THCS 90': 8/2/2/4 · 45': 8/2/2/3) · đáp án Phần I hợp lệ ·
//         Phần I không hình · ≥1 bài tự luận có hình · tenDe ↔ phút · Phần III có đáp án ·
//         Phần IV có lời giải · mức độ hợp lệ · ma ASCII.
//   CẢNH BÁO: phân bố mức độ lệch đề xuất · số lần mỗi chữ đáp án lệch đều.
// ═══════════════════════════════════════════════════════════════════════════
"use strict";
const fs = require("fs");
const path = require("path");
const H = require(path.join(__dirname, "hieuhoc_template.js"));
const { AlignmentType } = require("docx");

// ── KHUNG_DE_THPT (HP 28.2) ──────────────────────────────────────────────
const KHUNG_THPT = {
  90: { I: { soCau: 12, diem: 3, mucDo: { NB: 3, TH: 4, VD: 3, VDC: 2 } },
        II: { soCau: 3, diem: 3 },
        III: { soCau: 4, diem: 2, mucDo: { VD: 2, VDC: 2 } },
        IV: { soCau: 2, diem: 2, mucDo: { VD: 1, VDC: 1 } } },
  45: { I: { soCau: 8, diem: 2, mucDo: { NB: 2, TH: 3, VD: 2, VDC: 1 } },
        II: { soCau: 2, diem: 2 },
        III: { soCau: 4, diem: 2, mucDo: { VD: 2, VDC: 2 } },
        IV: { soCau: 2, diem: 4, mucDo: { VD: 1, VDC: 1 } } },
};
// ── KHUNG_DE_THCS (HP 28 · Phụ lục môn THCS §8) ───────────────────────────
// [40z 2026-12-15 · OB Vật Lí] Thêm khung THCS để builder nhận BIẾT CẤP, dùng chung
//   THCS (lớp 6–9) + THPT (10–12). Một file, hai khung — tránh tách file gây lệch version.
//   THCS: I 8 câu/2đ · II 2 câu×4 ý/2đ · III 2 câu/1đ · IV 3 bài(45')/4 bài(90') / 5đ (TN 5đ + TL 5đ).
const KHUNG_THCS = {
  90: { I: { soCau: 8, diem: 2, mucDo: { NB: 2, TH: 3, VD: 2, VDC: 1 } },
        II: { soCau: 2, diem: 2 },
        III: { soCau: 2, diem: 1, mucDo: { VD: 1, VDC: 1 } },
        IV: { soCau: 4, diem: 5, mucDo: { TH: 1, VD: 1, VDC: 1, NC: 1 } } },
  45: { I: { soCau: 8, diem: 2, mucDo: { NB: 2, TH: 3, VD: 2, VDC: 1 } },
        II: { soCau: 2, diem: 2 },
        III: { soCau: 2, diem: 1, mucDo: { VD: 1, VDC: 1 } },
        IV: { soCau: 3, diem: 5, mucDo: { TH: 1, VD: 1, VDC: 1 } } },
};
const BANG_KHUNG = { THCS: KHUNG_THCS, THPT: KHUNG_THPT };
// Suy cấp: ưu tiên de.cap ("THCS"/"THPT"); nếu thiếu → đọc lớp trong mã (VL6_… → 6 → THCS;
//   VL10_… → 10 → THPT). Không đọc được → THPT (giữ hành vi cũ, không phá đề THPT đang chạy).
function capCuaDe(de) {
  if (de && de.cap && /^(THCS|THPT)$/i.test(de.cap)) return de.cap.toUpperCase();
  const m = /^[A-Za-z]+(\d{1,2})_/.exec((de && de.ma) || "");
  const lop = m ? parseInt(m[1], 10) : null;
  if (lop != null) return lop <= 9 ? "THCS" : "THPT";
  return "THPT";
}
const layKhung = de => BANG_KHUNG[capCuaDe(de)][de.thoiLuong];
// Mã môn (chữ cái đầu mã bài): VL6_… → "VL"; DS7_… → "DS". Dùng để miễn cửa hình cho DS/XS.
const monCuaDe = de => { const m = /^([A-Za-z]+)\d/.exec((de && de.ma) || ""); return m ? m[1].toUpperCase() : ""; };
// KHUNG giữ tên cũ (= khung THPT) để tương thích ngược nơi nào còn require KHUNG.
const KHUNG = KHUNG_THPT;
const MUC = ["NB", "TH", "VD", "VDC", "NC"];
const fmt = n => (Number.isInteger(n) ? n.toFixed(1) : String(n)).replace(".", ",");

function tenDeMacDinh(de) {
  return de.thoiLuong === 45
    ? `Đề kiểm tra 45 phút - Chương ${de.chuong} - Đề ${de.bo}`
    : `Đề kiểm tra cuối chương ${de.chuong} - 90 phút - Đề ${de.bo}`;
}

// ── KIỂM MA TRẬN ─────────────────────────────────────────────────────────
function kiemMaTran(de) {
  const loi = [], canhBao = [];
  const K = layKhung(de);
  if (!K) return { loi: [`thoiLuong phải là 45 hoặc 90 (đang là ${de.thoiLuong}).`], canhBao };
  if (!["A", "B"].includes(de.bo)) loi.push(`bo phải là "A" hoặc "B" (đang là ${de.bo}).`);
  if (!de.ma || !/^[A-Z0-9_]+$/.test(de.ma)) loi.push(`ma phải là mã ASCII in hoa, vd "VL10_CH02" (đang là ${de.ma}).`);
  const tenDe = de.tenDe || tenDeMacDinh(de);
  if (!de.tenDe && !de.chuong) loi.push('Thiếu "chuong" (cần để tự đặt tenDe).');
  if (de.thoiLuong === 45 && (!/45 phút/i.test(tenDe) || /90/.test(tenDe) || /cuối chương/i.test(tenDe)))
    loi.push(`tenDe "${tenDe}" không khớp đề 45 phút (Instructions §9: đề 45 ghi "45 phút", không ghi "cuối chương").`);
  if (de.thoiLuong === 90 && (/45/.test(tenDe) || !(/90 phút/i.test(tenDe) || /cuối chương/i.test(tenDe))))
    loi.push(`tenDe "${tenDe}" không khớp đề 90 phút (ghi "90 phút" hoặc "cuối chương").`);
  if (/[\u2013\u2014\u2212]/.test(tenDe)) loi.push("tenDe chứa gạch dài/dấu trừ Unicode: dùng gạch nối thường \"-\".");

  const phan = { I: de.phanI || [], II: de.phanII || [], III: de.phanIII || [], IV: de.phanIV || [] };
  for (const p of ["I", "II", "III", "IV"])
    if (phan[p].length !== K[p].soCau)
      loi.push(`Phần ${p}: cần ${K[p].soCau} câu (đề ${de.thoiLuong}'), đang có ${phan[p].length}.`);

  const demMuc = (arr) => arr.reduce((m, x) => (m[x] = (m[x] || 0) + 1, m), {});
  const kiemMuc = (p, ds) => ds.forEach((m, i) => { if (!MUC.includes(m)) loi.push(`Phần ${p} câu ${i + 1}: mucDo "${m}" không hợp lệ (${MUC.join("/")}).`); });
  const soSanh = (p, ds) => {
    const thuc = demMuc(ds), chuan = K[p].mucDo;
    const lech = Object.keys({ ...chuan, ...thuc }).filter(k => (thuc[k] || 0) !== (chuan[k] || 0));
    if (lech.length) canhBao.push(`Phần ${p}: mức độ ${JSON.stringify(thuc)} lệch đề xuất ${JSON.stringify(chuan)}.`);
  };

  // Phần I
  phan.I.forEach((c, i) => {
    if (!Array.isArray(c.dapAn) || c.dapAn.length !== 4) loi.push(`Phần I câu ${i + 1}: cần đúng 4 phương án.`);
    if (!["A", "B", "C", "D"].includes(c.da)) loi.push(`Phần I câu ${i + 1}: da phải là A/B/C/D.`);
    if (c.coHinh || c.hinh || c.hinhBenPhai) loi.push(`Phần I câu ${i + 1}: Phần I KHÔNG có hình (Phụ lục §8).`);
  });
  kiemMuc("I", phan.I.map(c => c.mucDo));
  if (!loi.length) soSanh("I", phan.I.map(c => c.mucDo));
  const demDA = demMuc(phan.I.map(c => c.da));
  const deu = K.I.soCau / 4;
  if (["A", "B", "C", "D"].some(k => (demDA[k] || 0) !== deu))
    canhBao.push(`Phần I: số lần mỗi chữ đáp án ${JSON.stringify(demDA)} — nên đều ${deu} lần mỗi chữ.`);

  // Phần II
  phan.II.forEach((c, i) => {
    if (!Array.isArray(c.menhDe) || c.menhDe.length !== 4) loi.push(`Phần II câu ${i + 1}: cần đúng 4 mệnh đề.`);
    if (c.mucDo) kiemMuc(`II câu ${i + 1}`, c.mucDo);
  });
  // Phần III
  phan.III.forEach((c, i) => { if (c.dapAn == null || c.dapAn === "") loi.push(`Phần III câu ${i + 1}: thiếu dapAn.`); });
  kiemMuc("III", phan.III.map(c => c.mucDo));
  if (!loi.length) soSanh("III", phan.III.map(c => c.mucDo));
  // Phần IV
  phan.IV.forEach((c, i) => { if (!c.loiGiaiND) loi.push(`Phần IV bài ${i + 1}: thiếu loiGiaiND (bản GV).`); });
  kiemMuc("IV", phan.IV.map(c => c.mucDo));
  if (!loi.length) soSanh("IV", phan.IV.map(c => c.mucDo));
  if (phan.IV.some(c => c.diem != null)) {   // nếu đặt điểm từng bài → tổng phải khớp điểm Phần IV
    const tong = phan.IV.reduce((s, c) => s + (c.diem != null ? c.diem : K.IV.diem / K.IV.soCau), 0);
    if (Math.abs(tong - K.IV.diem) > 1e-6) canhBao.push(`Phần IV: tổng điểm từng bài = ${fmt(tong)} lệch điểm Phần IV = ${fmt(K.IV.diem)}.`);
  }
  // Cửa "≥1 bài có hình": chỉ BẮT BUỘC với các môn trong danh sách MON_BAT_BUOC_HINH (Phụ lục §8).
  //   Hiện: VL (Vật Lí) · HOA (Hóa Học) · HH (Hình học). Các môn khác — Đại số (DS), Xác suất (XS),
  //   Sinh Học (SH, khi mở), và MỌI môn mới — MẶC ĐỊNH MIỄN (không chặn), để thêm môn không vỡ build.
  //   Muốn bắt buộc hình cho một môn mới: thêm mã môn vào mảng dưới. Ghi đè từng đề: de.canHinh=true/false.
  const MON_BAT_BUOC_HINH = ["VL", "HOA", "HH"];
  const batBuocHinh = de.canHinh != null ? de.canHinh : MON_BAT_BUOC_HINH.includes(monCuaDe(de));
  if (batBuocHinh && phan.IV.length && !phan.IV.some(c => (c.coHinh && c.coHinh.length) || (c.hinhBenPhai && c.hinhBenPhai.imageBuffer)))
    loi.push("Phần IV: cần ≥ 1 bài tự luận có hình (thiết bị/hiện tượng/đồ thị) — Phụ lục §8.");

  return { loi, canhBao, tenDe };
}

// ── PHẦN IV bản HS: nhãn "Bài n. (x,x điểm)" — không mức độ, không nguồn, không lời giải ──
function tuLuanHS({ soBai, diem, deBai, cacCau, coHinh, hinhBenPhai }) {
  const nhan = [H.run(`Bài ${soBai}. (${fmt(diem)} điểm) `, { bold: true, size: H.SZ_CONTENT })];
  const kids = deBai ? [...nhan, ...H.toInline(deBai, { size: H.SZ_CONTENT })] : nhan;
  const out = [];
  if (hinhBenPhai && hinhBenPhai.imageBuffer) {
    out.push(H.paraCoHinhPhai(H.hinhVeTextBox(hinhBenPhai), kids, { before: H.THO_VUA, after: 0, justify: true }));
  } else {
    out.push(H.para(kids, { before: H.THO_VUA, after: 0, justify: true }));
    if (Array.isArray(coHinh)) out.push(...coHinh.flat(Infinity).filter(Boolean));
  }
  if (cacCau && cacCau.length) out.push(...H.layoutCauHoi(cacCau, { dai: !!(hinhBenPhai && hinhBenPhai.imageBuffer) }));
  return out;
}

// ── BẢNG MA TRẬN (cuối bản GV) ───────────────────────────────────────────
function bangMaTran(de) {
  const K = layKhung(de);
  const dem = (ds) => MUC.map(m => ds.filter(x => x === m).length);
  const hangPhan = (ten, ds, p) => [ten, String(K[p].soCau), ...dem(ds).map(String), fmt(K[p].diem)];
  const ii = (de.phanII || []).flatMap(c => c.mucDo || []);
  const rows = [
    hangPhan("I. Chọn đáp án", de.phanI.map(c => c.mucDo), "I"),
    hangPhan("II. Đúng/Sai (theo ý)", ii, "II"),
    hangPhan("III. Trả lời ngắn", de.phanIII.map(c => c.mucDo), "III"),
    hangPhan("IV. Tự luận", de.phanIV.map(c => c.mucDo), "IV"),
  ];
  rows[1][1] = `${K.II.soCau} × 4 ý`;
  return [
    H.para([H.run("BẢNG MA TRẬN ĐỀ (bản giáo viên)", { bold: true, size: H.SZ_CONTENT })],
      { before: H.THO_RONG, after: 6, keepNext: true }),
    H.bangSoLieu({ tieuDe: ["Phần", "Số câu", "NB", "TH", "VD", "VDC", "NC", "Điểm"], hang: rows },
      { rongCot: [4, 2, 1, 1, 1, 1, 1, 1.4] }),
  ];
}

// ── DỰNG CHILDREN ────────────────────────────────────────────────────────
function dungChildren(de, ban) {
  const GV = ban === "GV";
  const K = layKhung(de);
  const tenDe = de.tenDe || tenDeMacDinh(de);
  const C = [];
  const P = x => C.push(...(Array.isArray(x) ? x : [x]));
  const LG = lg => { if (GV && lg) P(H.loiGiai(lg)); };

  P(H.headerDeKiemTra({ tenDe: tenDe.toUpperCase(), phut: de.thoiLuong }));

  P(H.tieuDePhanI_DeKT(K.I.soCau, fmt(K.I.diem)));
  de.phanI.forEach((c, i) => {
    P(H.cauTracNghiem({ soCau: i + 1, cauHoi: c.cauHoi, dapAn: c.dapAn, thamChieu: GV ? c.thamChieu : undefined }));
    LG(c.loiGiai);
  });
  if (GV) P(H.bangDapAnPhanI(de.phanI.map(c => c.da)));

  P(H.tieuDePhanII_DeKT(K.II.soCau, 4, fmt(K.II.diem)));
  de.phanII.forEach((c, i) => {
    P(H.danDungSai(i + 1, c.moTa));
    if (GV && c.thamChieu) P(H.para([H.run(`(${c.thamChieu})`, { italic: true, color: H.C_GRAY, size: H.SZ_SMALL })], { before: 0, after: 4 }));
    if (Array.isArray(c.coHinh)) P(c.coHinh.flat(Infinity).filter(Boolean));
    P(H.bangDungSai(c.menhDe, { banHS: !GV }));
    LG(c.loiGiai);
  });

  P(H.tieuDePhanIII_DeKT(K.III.soCau, fmt(K.III.diem)));
  de.phanIII.forEach((c, i) => {
    P(H.traLoiNgan({ soCau: i + 1, cauHoi: c.cauHoi, dapAn: c.dapAn, thamChieu: GV ? c.thamChieu : undefined, anDapAn: !GV }));
    LG(c.loiGiai);
  });

  P(H.tieuDePhanIV_DeKT(K.IV.soCau, fmt(K.IV.diem)));
  const diemDeu = K.IV.diem / K.IV.soCau;
  de.phanIV.forEach((c, i) => {
    const diemBai = (c.diem != null ? c.diem : diemDeu);   // cho phép ĐIỂM từng bài (THCS 3 bài/5đ: 1,5-1,5-2,0); thiếu → chia đều
    if (GV) P(H.tuLuanBTVN({ soBai: i + 1, mucDo: c.mucDo, diem: diemBai, deBai: c.deBai, cacCau: c.cacCau,
      thamChieu: c.thamChieu, loiGiaiND: c.loiGiaiND, coHinh: c.coHinh, hinhBenPhai: c.hinhBenPhai }));
    else P(tuLuanHS({ soBai: i + 1, diem: diemBai, deBai: c.deBai, cacCau: c.cacCau, coHinh: c.coHinh, hinhBenPhai: c.hinhBenPhai }));
  });

  P(H.para([H.run("HẾT", { bold: true, size: H.SZ_CONTENT })], { align: AlignmentType.CENTER, before: H.THO_RONG, after: 0 }));
  if (GV) P(bangMaTran(de));
  return { children: C, tenDe };
}

// ── API ──────────────────────────────────────────────────────────────────
function tenFile(de, ban) { return `DEKT__${de.ma}__${de.thoiLuong}${de.bo}__${ban}.docx`; }

function kiemHoacDung(de) {
  const { loi, canhBao } = kiemMaTran(de);
  canhBao.forEach(c => console.warn(`[CẢNH BÁO MA TRẬN] ${c}`));
  if (loi.length) throw new Error("[CHẶN ĐỀ] " + loi.length + " lỗi ma trận:\n" + loi.map((l, i) => `   ${i + 1}. ${l}`).join("\n"));
}

/** Dựng + xuất một bản. ban: "GV" | "HS". Trả đường dẫn file. */
async function dungDe(de, { ban = "GV", thuMuc = process.cwd(), out } = {}) {
  if (!["GV", "HS"].includes(ban)) throw new Error(`[build_dekt] ban phải là GV hoặc HS (đang là ${ban}).`);
  kiemHoacDung(de);
  const { children, tenDe } = dungChildren(de, ban);
  const doc = H.taoTaiLieuDeKT({ tenDe, children });
  const dich = out || path.join(thuMuc, tenFile(de, ban));
  fs.mkdirSync(path.dirname(path.resolve(dich)), { recursive: true });
  // soHinh (tuỳ chọn) = { GV: n, HS: m } — số hình nhúng mong đợi; kiemMay chặn nếu lệch (bắt hình bị nuốt).
  const soHinh = de.soHinh && typeof de.soHinh[ban] === "number" ? de.soHinh[ban] : undefined;
  await H.xuatFile(doc, dich, soHinh != null ? { soHinh } : {});
  return dich;
}

/** Xuất theo cờ ban: "GV" | "HS" | "CA" (cả hai). */
async function xuat(de, { ban = "CA", thuMuc = process.cwd() } = {}) {
  const ds = ban === "CA" ? ["GV", "HS"] : [ban];
  const ra = [];
  for (const b of ds) ra.push(await dungDe(de, { ban: b, thuMuc }));
  return ra;
}

function _docCo(argv) {
  const co = { ban: "CA", thuMuc: null, bo: null, data: null };
  for (const a of argv) {
    if (/^ban=/i.test(a)) co.ban = a.split("=")[1].toUpperCase();
    else if (/^[AB]$/.test(a)) co.bo = a;
    else if (!co.data && /\.(js|json)$/i.test(a)) co.data = a;
    else co.thuMuc = a;
  }
  if (!["GV", "HS", "CA"].includes(co.ban)) throw new Error(`[build_dekt] cờ ban=${co.ban} không hợp lệ (GV|HS|CA).`);
  return co;
}

/**
 * Gọi ở CUỐI file entry đề:  DK.chay(DE, module, { thuMuc: __dirname })
 * - Chạy trực tiếp (node build_de90_A.js [ban=..] [thư_mục_ra]) → ghi file.
 * - Bị require bởi gop_chuong/noi_tai_lieu → dựng bản GV qua cửa template (được bắt), không ghi file.
 */
function chay(de, mod, { thuMuc } = {}) {
  if (require.main === mod) {
    const co = _docCo(process.argv.slice(2));
    const dir = co.thuMuc || thuMuc || process.cwd();
    xuat(de, { ban: co.ban, thuMuc: dir })
      .then(ds => ds.forEach(p => console.log("OK →", p)))
      .catch(e => { console.error(e.message || e); process.exit(1); });
  } else {
    kiemHoacDung(de);
    const { children, tenDe } = dungChildren(de, "GV");
    H.taoTaiLieuDeKT({ tenDe, children });
  }
}

module.exports = { H, KHUNG, KHUNG_THCS, KHUNG_THPT, BANG_KHUNG, capCuaDe, monCuaDe, layKhung, kiemMaTran, dungChildren, dungDe, xuat, chay, tenFile };

// ── CLI: node build_dekt.js <de_data.js|.json> [A|B] [ban=GV|HS|CA] [thư_mục_ra] ──
if (require.main === module) {
  (async () => {
    const co = _docCo(process.argv.slice(2));
    if (!co.data) throw new Error("Dùng: node build_dekt.js <de_data.js|.json> [A|B] [ban=GV|HS|CA] [thư_mục_ra]");
    const p = path.resolve(co.data);
    let d = p.endsWith(".json") ? JSON.parse(fs.readFileSync(p, "utf8")) : require(p);
    if (d && (d.A || d.B) && !d.phanI) {
      if (!co.bo) throw new Error("File dữ liệu có cả đề A và B: thêm tham số A hoặc B.");
      d = d[co.bo];
    }
    const ra = await xuat(d, { ban: co.ban, thuMuc: co.thuMuc || path.dirname(p) });
    ra.forEach(x => console.log("OK →", x));
  })().catch(e => { console.error(e.message || e); process.exit(1); });
}
