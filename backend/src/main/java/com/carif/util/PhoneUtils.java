package com.carif.util;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Utility for validating and normalizing Vietnamese phone numbers into
 * international E.164 SMS format (+84...).
 */
public final class PhoneUtils {

    private static final Pattern VN_PHONE_PATTERN =
            Pattern.compile("^(?:\\+?84|0)([35789]\\d{8}|2\\d{9})$");

    private PhoneUtils() {
    }

    /**
     * Validates and converts a Vietnamese phone number to +84 format.
     * Examples: 0901234567 -> +84901234567, +84901234567 -> +84901234567.
     *
     * @param rawPhone raw phone string supplied by client
     * @return normalized phone string starting with +84
     * @throws IllegalArgumentException if blank, all-zeros, or invalid Vietnamese format
     */
    public static String normalizeVietnamPhone(String rawPhone) {
        if (rawPhone == null || rawPhone.isBlank()) {
            throw new IllegalArgumentException("Vui lòng nhập số điện thoại Việt Nam hợp lệ.");
        }
        String compact = rawPhone.trim().replaceAll("[\\s.\\-()]+", "");
        if ("0000000000".equals(compact) || compact.matches("^(\\+?84|0)?0{6,}$")) {
            throw new IllegalArgumentException("Số điện thoại Việt Nam không hợp lệ.");
        }
        Matcher matcher = VN_PHONE_PATTERN.matcher(compact);
        if (!matcher.matches()) {
            throw new IllegalArgumentException("Số điện thoại Việt Nam không hợp lệ (VD: 0901234567 hoặc +84901234567).");
        }
        return "+84" + matcher.group(1);
    }

    /**
     * Normalizes an optional phone field if non-blank; returns null when blank.
     */
    public static String normalizeOptionalVietnamPhone(String rawPhone) {
        if (rawPhone == null || rawPhone.isBlank()) {
            return null;
        }
        return normalizeVietnamPhone(rawPhone);
    }
}
