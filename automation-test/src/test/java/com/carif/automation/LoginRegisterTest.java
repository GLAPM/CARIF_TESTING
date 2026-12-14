package com.carif.automation;

import java.time.Duration;
import java.util.Locale;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.Assert;
import org.testng.annotations.AfterClass;
import org.testng.annotations.BeforeClass;
import org.testng.annotations.Test;

public class LoginRegisterTest {

    private static final String BASE_URL =
            System.getProperty(
                    "carif.baseUrl",
                    "http://127.0.0.1:5500/CARIF_BACKUP_V2.0/CARIF/frontend");

    private WebDriver driver;
    private WebDriverWait wait;

    @BeforeClass(alwaysRun = true)
    public void setUp() {
        ChromeOptions options = new ChromeOptions();
        options.addArguments("--start-maximized", "--remote-allow-origins=*");
        if (Boolean.parseBoolean(System.getProperty("headless", "false"))) {
            options.addArguments("--headless=new", "--window-size=1920,1080");
        }
        driver = new ChromeDriver(options);
        driver.manage().timeouts().implicitlyWait(Duration.ZERO);
        driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(30));
        wait = new WebDriverWait(driver, Duration.ofSeconds(15));
    }

    @AfterClass(alwaysRun = true)
    public void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }

    @Test(priority = 1, groups = "smoke", description = "Đăng nhập hợp lệ bằng tài khoản Super Admin")
    public void testLoginValid() {
        openLoginPage();
        login("admin.soc@carif.vn", "123456");

        wait.until(ExpectedConditions.or(
                ExpectedConditions.urlContains("admin.html"),
                ExpectedConditions.visibilityOfElementLocated(By.id("socLockAlert"))));
        if (!driver.getCurrentUrl().contains("admin.html")) {
            WebElement alert = driver.findElement(By.id("socLockAlert"));
            Assert.fail("Đăng nhập Super Admin thất bại: " + alert.getText());
        }
        Assert.assertTrue(driver.getCurrentUrl().contains("admin.html"));

        Object token = ((JavascriptExecutor) driver)
                .executeScript("return window.localStorage.getItem('carif_token');");
        Assert.assertNotNull(token, "JWT token phải được lưu sau khi đăng nhập.");
        Assert.assertFalse(String.valueOf(token).isBlank(), "JWT token không được rỗng.");
    }

    @Test(priority = 2, description = "Đăng nhập sai phải hiện thông báo và giữ ở login.html")
    public void testLoginInvalid() {
        openLoginPage();
        type(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("loginIdentifier"))),
                "sai.taikhoan@carif.vn");
        type(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("loginPassword"))), "000000");
        ((JavascriptExecutor) driver).executeAsyncScript(
                "var done = arguments[arguments.length - 1];"
                        + "handleLoginSubmit({ preventDefault: function() {} }).then(done).catch(done);");

        wait.until(ExpectedConditions.or(
                ExpectedConditions.visibilityOfElementLocated(By.id("socLockAlert")),
                ExpectedConditions.not(ExpectedConditions.urlContains("login.html"))));
        WebElement notice = driver.findElement(By.id("socLockAlert"));
        String text = notice.getText().trim().toUpperCase(Locale.ROOT);
        Assert.assertTrue(
                text.contains("SAI") || text.contains("LỖI") || text.contains("KHÔNG CHÍNH XÁC"),
                "Thông báo đăng nhập sai phải rõ ràng. Thực tế: " + notice.getText());
        Assert.assertTrue(driver.getCurrentUrl().contains("login.html"));
    }

    @Test(priority = 3, groups = "smoke", description = "Trang đăng ký phải tải đủ các trường chính")
    public void testSignupPageLocators() {
        driver.get(BASE_URL + "/signup.html");
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupForm")));

        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupName"))).isDisplayed());
        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupEmail"))).isDisplayed());
        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupPhone"))).isDisplayed());
        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupPassword"))).isDisplayed());
        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("btnSendOtp"))).isDisplayed());
        Assert.assertTrue(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("btnSubmit"))).isDisplayed());
    }

    @Test(priority = 4, description = "Đăng ký phải chặn email sai, điện thoại sai và mật khẩu yếu")
    public void testSignupValidation() {
        driver.get(BASE_URL + "/signup.html");
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupForm")));

        WebElement email = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupEmail")));
        type(email, "email-khong-hop-le");
        ((JavascriptExecutor) driver).executeAsyncScript(
                "var done = arguments[arguments.length - 1];"
                        + "handleSendSignupOtp().then(done).catch(done);");

        WebElement alert = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupAlert")));
        Assert.assertTrue(alert.getText().contains("Email") || alert.getText().contains("Gmail"),
                "Email sai phải hiển thị lỗi. Thực tế: " + alert.getText());

        WebElement phone = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupPhone")));
        type(phone, "0000000000");
        Object phoneError = ((JavascriptExecutor) driver).executeScript(
                "try { window.CarifAuth.normalizeVietnamPhone(arguments[0]); return ''; }"
                        + "catch (e) { return e.message; }",
                "0000000000");
        Assert.assertTrue(String.valueOf(phoneError).contains("Số điện thoại Việt Nam không hợp lệ"));

        WebElement password = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupPassword")));
        type(password, "1234567");
        WebElement strength = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("strengthLabel")));
        Assert.assertEquals(strength.getText().trim(), "Yếu");
    }

    @Test(priority = 5, description = "Gửi OTP với email hợp lệ phải mở ô nhập mã 6 số")
    public void testSignupSendOtp() {
        driver.get(BASE_URL + "/signup.html");
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupForm")));

        String email = "carif.assignment." + System.currentTimeMillis() + "@gmail.com";
        type(wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupEmail"))), email);
        ((JavascriptExecutor) driver).executeAsyncScript(
                "var done = arguments[arguments.length - 1];"
                        + "handleSendSignupOtp().then(done).catch(done);");

        WebElement otpBox = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("otpVerificationBox")));
        WebElement otpInput = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("signupOtpCode")));
        Assert.assertTrue(otpBox.isDisplayed());
        Assert.assertEquals(otpInput.getAttribute("maxlength"), "6");
    }

    private void openLoginPage() {
        driver.get(BASE_URL + "/login.html");
        clearSession();
        driver.navigate().refresh();
        wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("loginForm")));
    }

    private void login(String email, String password) {
        WebElement emailInput = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("loginIdentifier")));
        WebElement passwordInput = wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("loginPassword")));
        WebElement submitButton = wait.until(
                ExpectedConditions.elementToBeClickable(By.cssSelector("button#submitBtn[type='submit']")));

        type(emailInput, email);
        type(passwordInput, password);
        ((JavascriptExecutor) driver).executeScript("arguments[0].click();", submitButton);
    }

    private void clearSession() {
        driver.manage().deleteAllCookies();
        ((JavascriptExecutor) driver).executeScript(
                "window.localStorage.clear(); window.sessionStorage.clear();");
    }

    private void clickWithJavascript(By locator) {
        WebElement element = wait.until(ExpectedConditions.presenceOfElementLocated(locator));
        ((JavascriptExecutor) driver).executeScript("arguments[0].click();", element);
    }

    private void type(WebElement element, String value) {
        ((JavascriptExecutor) driver).executeScript(
                "arguments[0].removeAttribute('readonly');", element);
        ((JavascriptExecutor) driver).executeScript(
                "arguments[0].value = arguments[1];"
                        + "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));"
                        + "arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
                element, value);
    }
}
