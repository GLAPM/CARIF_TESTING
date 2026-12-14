package com.carif.service;

import jakarta.mail.MessagingException;
import jakarta.mail.internet.MimeMessage;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.MailException;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.mail.javamail.MimeMessageHelper;
import org.springframework.stereotype.Service;

import java.io.UnsupportedEncodingException;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.SecureRandom;
import java.time.Instant;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.regex.Pattern;

/**
 * Service generating, mailing, and verifying 6-digit Gmail OTP codes
 * using JavaMailSender with a 3-minute TTL.
 */
@Service
public class EmailOtpService {

    private static final long OTP_TTL_SECONDS = 180;
    private static final long VERIFIED_GRACE_SECONDS = 600;
    private static final Pattern EMAIL_PATTERN =
            Pattern.compile("^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$");

    private final JavaMailSender mailSender;
    private final String mailUsername;
    private final String mailPassword;
    private final SecureRandom secureRandom = new SecureRandom();
    private final Map<String, OtpEntry> otpStore = new ConcurrentHashMap<>();

    public EmailOtpService(JavaMailSender mailSender,
                           @Value("${spring.mail.username:}") String mailUsername,
                           @Value("${spring.mail.password:}") String mailPassword) {
        this.mailSender = mailSender;
        this.mailUsername = mailUsername != null ? mailUsername.trim() : "";
        this.mailPassword = mailPassword != null ? mailPassword.trim() : "";
    }

    public String normalizeEmail(String rawEmail) {
        if (rawEmail == null) return "";
        return rawEmail.trim().toLowerCase();
    }

    public void validateEmailFormat(String email) {
        if (email == null || email.isBlank() || !EMAIL_PATTERN.matcher(email).matches()) {
            throw new IllegalArgumentException("Địa chỉ Email không hợp lệ.");
        }
    }

    public void sendOtp(String rawEmail, String purpose) {
        String email = normalizeEmail(rawEmail);
        validateEmailFormat(email);

        if (mailUsername.isBlank()
                || mailUsername.contains("DIEN_GMAIL_CUA_BAN")
                || mailPassword.isBlank()
                || mailPassword.contains("DIEN_APP_PASSWORD")) {
            throw new IllegalStateException(
                    "Chưa cấu hình Gmail SMTP thật trong application.properties (vui lòng thay spring.mail.username và App Password 16 ký tự).");
        }

        String otpCode = String.format("%06d", secureRandom.nextInt(1_000_000));
        Instant now = Instant.now();

        sendLuxuryHtmlEmail(email, otpCode, purpose);

        otpStore.put(email, new OtpEntry(
                otpCode,
                now.plusSeconds(OTP_TTL_SECONDS),
                false,
                null
        ));
    }

    public void verifyOtp(String rawEmail, String rawOtp) {
        String email = normalizeEmail(rawEmail);
        validateEmailFormat(email);
        String cleanOtp = rawOtp != null ? rawOtp.trim() : "";
        if (!cleanOtp.matches("^\\d{6}$")) {
            throw new IllegalArgumentException("Mã OTP phải gồm đúng 6 chữ số.");
        }

        OtpEntry entry = otpStore.get(email);
        if (entry == null) {
            throw new IllegalArgumentException("Chưa có mã OTP cho email này. Vui lòng bấm Gửi mã OTP trước.");
        }
        if (Instant.now().isAfter(entry.expiresAt())) {
            otpStore.remove(email);
            throw new IllegalArgumentException("Mã OTP đã hết hạn (quá 3 phút). Vui lòng yêu cầu gửi lại mã mới.");
        }
        boolean matched = MessageDigest.isEqual(
                entry.code().getBytes(StandardCharsets.UTF_8),
                cleanOtp.getBytes(StandardCharsets.UTF_8)
        );
        if (!matched) {
            throw new IllegalArgumentException("Mã OTP 6 chữ số không chính xác.");
        }

        otpStore.put(email, new OtpEntry(
                entry.code(),
                entry.expiresAt(),
                true,
                Instant.now().plusSeconds(VERIFIED_GRACE_SECONDS)
        ));
    }

    public void verifyAndConsumeOtp(String rawEmail, String rawOtp) {
        String email = normalizeEmail(rawEmail);
        verifyOtp(email, rawOtp);
        otpStore.remove(email);
    }

    public boolean consumeVerifiedEmail(String rawEmail) {
        String email = normalizeEmail(rawEmail);
        OtpEntry entry = otpStore.get(email);
        if (entry == null || !entry.verified() || entry.verifiedUntil() == null) {
            return false;
        }
        if (Instant.now().isAfter(entry.verifiedUntil())) {
            otpStore.remove(email);
            return false;
        }
        otpStore.remove(email);
        return true;
    }

    private void sendLuxuryHtmlEmail(String recipientEmail, String otpCode, String purpose) {
        boolean isReset = "RESET_PASSWORD".equalsIgnoreCase(purpose);
        String subject = isReset
                ? "[CAR:IF] Mã OTP Khôi Phục Mật Khẩu VIP (" + otpCode + ")"
                : "[CAR:IF] Mã Xác Thực Email Đăng Ký Thành Viên (" + otpCode + ")";
        String headline = isReset
                ? "Yêu Cầu Khôi Phục Mật Khẩu Tài Khoản"
                : "Xác Thực Email Đăng Ký Thành Viên VIP";
        String subtitle = isReset
                ? "Quý khách vừa yêu cầu đặt lại mật khẩu tại hệ thống <strong>CAR:IF Exclusive Showroom</strong>. Vui lòng sử dụng mã OTP 6 chữ số dưới đây để hoàn tất:"
                : "Chào mừng Quý khách đến với <strong>CAR:IF Exclusive Showroom</strong>. Vui lòng nhập mã OTP 6 chữ số dưới đây để xác thực địa chỉ Gmail của Quý khách:";

        String html = """
                <!DOCTYPE html>
                <html lang="vi">
                <body style="margin:0;padding:0;background-color:#0B0D10;font-family:'Helvetica Neue',Arial,sans-serif;color:#F3F4F6;">
                  <table width="100%%" cellpadding="0" cellspacing="0" style="background-color:#0B0D10;padding:36px 16px;">
                    <tr>
                      <td align="center">
                        <table width="100%%" cellpadding="0" cellspacing="0" style="max-width:540px;background-color:#13161F;border:1px solid rgba(212,175,55,0.35);border-radius:18px;overflow:hidden;">
                          <tr>
                            <td style="padding:28px 32px;background:linear-gradient(135deg,#0B0D10 0%%,#1B1F2A 100%%);border-bottom:1px solid rgba(212,175,55,0.28);text-align:center;">
                              <div style="font-size:24px;font-weight:900;letter-spacing:4px;color:#FFFFFF;">CAR<span style="color:#D4AF37;">:</span>IF</div>
                              <div style="margin-top:6px;font-size:10px;letter-spacing:2.5px;text-transform:uppercase;color:#D4AF37;">Exclusive Porsche &amp; BMW Showroom</div>
                            </td>
                          </tr>
                          <tr>
                            <td style="padding:32px;">
                              <h1 style="margin:0 0 12px 0;font-size:20px;font-weight:700;color:#FFFFFF;">%s</h1>
                              <p style="margin:0 0 24px 0;font-size:14px;line-height:1.65;color:#CBD5E1;">%s</p>
                              <div style="background-color:#0B0D10;border:1px dashed #D4AF37;border-radius:14px;padding:22px;text-align:center;margin-bottom:24px;">
                                <div style="font-size:11px;text-transform:uppercase;letter-spacing:2px;color:#94A3B8;margin-bottom:8px;">MÃ XÁC THỰC OTP (6 CHỮ SỐ)</div>
                                <div style="font-size:36px;font-weight:900;letter-spacing:10px;color:#D4AF37;font-family:Consolas,Monaco,monospace;">%s</div>
                                <div style="margin-top:10px;font-size:12px;color:#94A3B8;">Hiệu lực trong <strong style="color:#FFFFFF;">3 phút</strong> • Tuyệt đối không chia sẻ cho bất kỳ ai</div>
                              </div>
                              <p style="margin:0;font-size:12px;line-height:1.6;color:#94A3B8;">
                                Nếu Quý khách không thực hiện yêu cầu này, vui lòng bỏ qua email hoặc liên hệ ngay Trung tâm An ninh &amp; Concierge VIP của CAR:IF qua hotline <strong style="color:#FFFFFF;">1900 8888</strong>.
                              </p>
                            </td>
                          </tr>
                          <tr>
                            <td style="padding:18px 32px;background-color:#0E1017;border-top:1px solid rgba(255,255,255,0.08);text-align:center;font-size:11px;color:#64748B;">
                              © 2026 CAR:IF Exclusive Showroom • Security &amp; Concierge Division
                            </td>
                          </tr>
                        </table>
                      </td>
                    </tr>
                  </table>
                </body>
                </html>
                """.formatted(headline, subtitle, otpCode);

        try {
            MimeMessage message = mailSender.createMimeMessage();
            MimeMessageHelper helper = new MimeMessageHelper(message, true, "UTF-8");
            helper.setFrom(mailUsername, "CAR:IF Exclusive Showroom");
            helper.setTo(recipientEmail);
            helper.setSubject(subject);
            helper.setText(html, true);
            mailSender.send(message);
        } catch (MessagingException | UnsupportedEncodingException | MailException ex) {
            throw new IllegalStateException("Không thể gửi email OTP qua Gmail SMTP: " + ex.getMessage(), ex);
        }
    }

    private record OtpEntry(String code, Instant expiresAt, boolean verified, Instant verifiedUntil) {
    }
}
