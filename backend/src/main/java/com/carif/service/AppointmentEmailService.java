package com.carif.service;

import jakarta.mail.MessagingException;
import jakarta.mail.internet.MimeMessage;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.MailException;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.MimeMessageHelper;
import org.springframework.stereotype.Service;

import java.io.UnsupportedEncodingException;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.text.NumberFormat;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.Locale;

/**
 * Calculates official Vietnamese rolling-cost quotations and sends
 * branded CAR:IF dealer appointment + quote confirmation HTML emails.
 */
@Service
public class AppointmentEmailService {

    private static final BigDecimal ROAD_AND_INSPECTION_FEE = new BigDecimal("2160000");
    private static final BigDecimal MANDATORY_TNDS_FEE = new BigDecimal("480000");
    private static final BigDecimal PLATE_FEE_MAJOR = new BigDecimal("20000000");
    private static final BigDecimal PLATE_FEE_PROVINCE = new BigDecimal("1000000");

    private final JavaMailSender mailSender;
    private final String mailUsername;
    private final String mailPassword;

    public AppointmentEmailService(JavaMailSender mailSender,
                                   @Value("${spring.mail.username:}") String mailUsername,
                                   @Value("${spring.mail.password:}") String mailPassword) {
        this.mailSender = mailSender;
        this.mailUsername = mailUsername != null ? mailUsername.trim() : "";
        this.mailPassword = mailPassword != null ? mailPassword.trim() : "";
    }

    public ShowroomInfo resolveShowroom(String rawShowroom) {
        String s = rawShowroom != null ? rawShowroom.trim().toLowerCase() : "";
        if (s.contains("hà nội") || s.contains("hanoi") || s.contains("tràng tiền")) {
            return new ShowroomInfo("HANOI", "CAR:IF Hà Nội – Tràng Tiền", "CAR:IF Hà Nội – Tràng Tiền",
                    new BigDecimal("0.12"), PLATE_FEE_MAJOR);
        }
        if (s.contains("hồ chí minh") || s.contains("tphcm") || s.contains("hcm") || s.contains("nguyễn huệ")) {
            return new ShowroomInfo("TPHCM", "CAR:IF TP.HCM – Nguyễn Huệ", "CAR:IF TP.HCM – Nguyễn Huệ",
                    new BigDecimal("0.10"), PLATE_FEE_MAJOR);
        }
        return new ShowroomInfo("DANANG", "CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh", "CAR:IF Đà Nẵng – 158 NVL",
                new BigDecimal("0.10"), PLATE_FEE_PROVINCE);
    }

    public RollingBreakdown calculateRollingBreakdown(BigDecimal basePriceVnd, ShowroomInfo showroom) {
        BigDecimal safeBase = basePriceVnd != null ? basePriceVnd : new BigDecimal("10990000000");
        BigDecimal regTax = safeBase.multiply(showroom.taxRate()).setScale(0, RoundingMode.HALF_UP);
        BigDecimal plateFee = showroom.plateFeeVnd();
        BigDecimal otherFees = ROAD_AND_INSPECTION_FEE.add(MANDATORY_TNDS_FEE);
        BigDecimal grandTotal = safeBase.add(regTax).add(plateFee).add(otherFees);
        int taxPercent = showroom.taxRate().multiply(new BigDecimal("100")).intValue();
        return new RollingBreakdown(
                safeBase,
                taxPercent,
                regTax,
                plateFee,
                ROAD_AND_INSPECTION_FEE,
                MANDATORY_TNDS_FEE,
                otherFees,
                grandTotal
        );
    }

    public EmailDispatchResult sendDealerQuoteConfirmationEmail(String recipientEmail,
                                                                String customerName,
                                                                String normalizedPhone,
                                                                String carName,
                                                                String variantName,
                                                                String bookingCode,
                                                                String quoteCode,
                                                                LocalDate appointmentDate,
                                                                ShowroomInfo showroom,
                                                                RollingBreakdown quote) {
        if (recipientEmail == null || recipientEmail.isBlank()) {
            return new EmailDispatchResult(false, "Không có địa chỉ email người nhận.");
        }
        if (mailUsername.isBlank()
                || mailUsername.contains("DIEN_GMAIL_CUA_BAN")
                || mailPassword.isBlank()
                || mailPassword.contains("DIEN_APP_PASSWORD")) {
            return new EmailDispatchResult(false,
                    "Lịch hẹn & báo giá đã lưu MySQL; chưa gửi Gmail vì application.properties chưa cấu hình App Password thật.");
        }

        String formattedDate = appointmentDate != null
                ? appointmentDate.format(DateTimeFormatter.ofPattern("dd/MM/yyyy"))
                : LocalDate.now().plusDays(1).format(DateTimeFormatter.ofPattern("dd/MM/yyyy"));

        String subject = "[CAR:IF] Xác Nhận Lịch Hẹn Xem Xe & Báo Giá Lăn Bánh – " + carName + " (" + bookingCode + ")";

        String html = """
                <!DOCTYPE html>
                <html lang="vi">
                <body style="margin:0;padding:0;background-color:#0B0D10;font-family:'Helvetica Neue',Arial,sans-serif;color:#F8FAFC;">
                  <table width="100%%" cellpadding="0" cellspacing="0" style="background-color:#0B0D10;padding:32px 16px;">
                    <tr>
                      <td align="center">
                        <table width="100%%" cellpadding="0" cellspacing="0" style="max-width:600px;background-color:#13161F;border:1px solid rgba(212,175,55,0.38);border-radius:20px;overflow:hidden;">
                          <tr>
                            <td style="padding:26px 32px;background:linear-gradient(135deg,#0B0D10 0%%,#1B1F2A 100%%);border-bottom:1px solid rgba(212,175,55,0.28);text-align:center;">
                              <div style="font-size:24px;font-weight:900;letter-spacing:4px;color:#FFFFFF;">CAR<span style="color:#D4AF37;">:</span>IF</div>
                              <div style="margin-top:6px;font-size:10px;letter-spacing:2.5px;text-transform:uppercase;color:#D4AF37;">Exclusive Porsche &amp; BMW Showroom</div>
                            </td>
                          </tr>
                          <tr>
                            <td style="padding:28px 32px;">
                              <h1 style="margin:0 0 10px 0;font-size:20px;color:#FFFFFF;">Xác Nhận Lịch Hẹn Xem Xe &amp; Bảng Báo Giá VIP</h1>
                              <p style="margin:0 0 20px 0;font-size:13.5px;line-height:1.65;color:#CBD5E1;">
                                Kính gửi Quý khách <strong style="color:#FFFFFF;">%s</strong>,<br>
                                Chuyên viên tư vấn cấp cao tại <strong style="color:#D4AF37;">%s</strong> đã tiếp nhận yêu cầu xem xe và trân trọng gửi bảng tạm tính chi phí lăn bánh chi tiết như sau:
                              </p>

                              <table width="100%%" cellpadding="0" cellspacing="0" style="background-color:#0E1017;border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:16px;margin-bottom:20px;font-size:13px;">
                                <tr><td style="padding:5px 0;color:#94A3B8;">Mã lịch hẹn:</td><td align="right" style="padding:5px 0;color:#D4AF37;font-weight:700;font-family:monospace;">%s</td></tr>
                                <tr><td style="padding:5px 0;color:#94A3B8;">Mã báo giá:</td><td align="right" style="padding:5px 0;color:#FFFFFF;font-family:monospace;">%s</td></tr>
                                <tr><td style="padding:5px 0;color:#94A3B8;">Mẫu xe quan tâm:</td><td align="right" style="padding:5px 0;color:#FFFFFF;font-weight:700;">%s (%s)</td></tr>
                                <tr><td style="padding:5px 0;color:#94A3B8;">Ngày hẹn tại đại lý:</td><td align="right" style="padding:5px 0;color:#34D399;font-weight:700;">%s</td></tr>
                                <tr><td style="padding:5px 0;color:#94A3B8;">Đại lý đón tiếp:</td><td align="right" style="padding:5px 0;color:#FFFFFF;font-weight:600;">%s</td></tr>
                                <tr><td style="padding:5px 0;color:#94A3B8;">SĐT liên hệ (+84):</td><td align="right" style="padding:5px 0;color:#FFFFFF;font-family:monospace;">%s</td></tr>
                              </table>

                              <div style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1.5px;color:#D4AF37;margin-bottom:10px;">
                                Bảng Tạm Tính Chi Phí Lăn Bánh Tại Đại Lý
                              </div>
                              <table width="100%%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;font-size:13px;margin-bottom:20px;">
                                <tr style="border-bottom:1px solid rgba(255,255,255,0.08);">
                                  <td style="padding:9px 0;color:#CBD5E1;">1. Giá niêm yết chính hãng (VAT)</td>
                                  <td align="right" style="padding:9px 0;color:#FFFFFF;font-weight:700;font-family:monospace;">%s</td>
                                </tr>
                                <tr style="border-bottom:1px solid rgba(255,255,255,0.08);">
                                  <td style="padding:9px 0;color:#CBD5E1;">2. Lệ phí trước bạ tạm tính (%d%%)</td>
                                  <td align="right" style="padding:9px 0;color:#FFFFFF;font-family:monospace;">%s</td>
                                </tr>
                                <tr style="border-bottom:1px solid rgba(255,255,255,0.08);">
                                  <td style="padding:9px 0;color:#CBD5E1;">3. Lệ phí cấp biển số</td>
                                  <td align="right" style="padding:9px 0;color:#FFFFFF;font-family:monospace;">%s</td>
                                </tr>
                                <tr style="border-bottom:1px solid rgba(255,255,255,0.08);">
                                  <td style="padding:9px 0;color:#CBD5E1;">4. Phí đăng kiểm &amp; bảo trì đường bộ</td>
                                  <td align="right" style="padding:9px 0;color:#FFFFFF;font-family:monospace;">%s</td>
                                </tr>
                                <tr style="border-bottom:1px solid rgba(255,255,255,0.08);">
                                  <td style="padding:9px 0;color:#CBD5E1;">5. Bảo hiểm TNDS bắt buộc</td>
                                  <td align="right" style="padding:9px 0;color:#FFFFFF;font-family:monospace;">%s</td>
                                </tr>
                                <tr>
                                  <td style="padding:12px 0;color:#D4AF37;font-weight:800;font-size:14px;">TỔNG CHI PHÍ LĂN BÁNH DỰ KIẾN</td>
                                  <td align="right" style="padding:12px 0;color:#D4AF37;font-weight:900;font-size:15px;font-family:monospace;">%s</td>
                                </tr>
                              </table>

                              <p style="margin:0;font-size:12px;line-height:1.6;color:#94A3B8;">
                                Ghi chú: Bảng tạm tính có hiệu lực trong 15 ngày. Quý khách vui lòng xuất trình mã lịch hẹn <strong style="color:#FFFFFF;">%s</strong> khi đến Showroom hoặc liên hệ Hotline Concierge <strong style="color:#FFFFFF;">1900 8888</strong> nếu cần điều chỉnh giờ đón tiếp.
                              </p>
                            </td>
                          </tr>
                          <tr>
                            <td style="padding:16px 32px;background-color:#0E1017;border-top:1px solid rgba(255,255,255,0.08);text-align:center;font-size:11px;color:#64748B;">
                              © 2026 CAR:IF Exclusive Showroom • Porsche &amp; BMW Authorized Experience
                            </td>
                          </tr>
                        </table>
                      </td>
                    </tr>
                  </table>
                </body>
                </html>
                """.formatted(
                escapeHtml(customerName),
                escapeHtml(showroom.displayAddress()),
                escapeHtml(bookingCode),
                escapeHtml(quoteCode),
                escapeHtml(carName),
                escapeHtml(variantName),
                escapeHtml(formattedDate),
                escapeHtml(showroom.displayAddress()),
                escapeHtml(normalizedPhone),
                formatVnd(quote.basePriceVnd()),
                quote.taxPercent(),
                formatVnd(quote.registrationTaxVnd()),
                formatVnd(quote.plateFeeVnd()),
                formatVnd(quote.roadFeeVnd()),
                formatVnd(quote.tndsFeeVnd()),
                formatVnd(quote.grandTotalVnd()),
                escapeHtml(bookingCode)
        );

        try {
            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
            helper.setFrom(mailUsername, "CAR:IF Exclusive Showroom");
            helper.setTo(recipientEmail);
            helper.setSubject(subject);
            helper.setText(html, true);
            mailSender.send(message);
            return new EmailDispatchResult(true, "Đã gửi email xác nhận & bảng tạm tính lăn bánh tới " + recipientEmail);
        } catch (MessagingException | UnsupportedEncodingException | MailException ex) {
            return new EmailDispatchResult(false,
                    "Lịch hẹn đã lưu MySQL, nhưng không thể gửi email qua Gmail SMTP: " + ex.getMessage());
        }
    }

    private static String formatVnd(BigDecimal amount) {
        NumberFormat nf = NumberFormat.getInstance(Locale.forLanguageTag("vi-VN"));
        return nf.format(amount != null ? amount : BigDecimal.ZERO) + " đ";
    }

    private static String escapeHtml(String s) {
        if (s == null) return "";
        return s.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\"", "&quot;")
                .replace("'", "&#39;");
    }

    public record ShowroomInfo(String provinceCode, String displayAddress, String shortLocation,
                               BigDecimal taxRate, BigDecimal plateFeeVnd) {
    }

    public record RollingBreakdown(BigDecimal basePriceVnd,
                                   int taxPercent,
                                   BigDecimal registrationTaxVnd,
                                   BigDecimal plateFeeVnd,
                                   BigDecimal roadFeeVnd,
                                   BigDecimal tndsFeeVnd,
                                   BigDecimal otherFeesVnd,
                                   BigDecimal grandTotalVnd) {
    }

    public record EmailDispatchResult(boolean sent, String message) {
    }
}
