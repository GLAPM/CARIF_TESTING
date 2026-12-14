package com.carif.automation;

import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.UnexpectedAlertBehaviour;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.Select;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.Assert;
import org.testng.annotations.AfterClass;
import org.testng.annotations.BeforeClass;
import org.testng.annotations.Test;

import java.time.Duration;

/** CRUD kho xe (admin.html): Thêm, Xem/Tìm, Sửa trạng thái, Xóa. */
public class InventoryCrudTest {

    private static final String BASE_URL = System.getProperty(
            "carif.baseUrl", "http://127.0.0.1:5500/CARIF_BACKUP_V2.0/CARIF/frontend");

    // VIN 17 ký tự, khác nhau mỗi lần chạy
    private final String vin = "TEST" + System.currentTimeMillis();
    private WebDriver driver;
    private WebDriverWait wait;

    @BeforeClass(alwaysRun = true)
    public void loginAsAdmin() {
        ChromeOptions options = new ChromeOptions();
        options.addArguments("--remote-allow-origins=*", "--window-size=1920,1080");
        options.setUnhandledPromptBehaviour(UnexpectedAlertBehaviour.IGNORE);
        if (Boolean.parseBoolean(System.getProperty("headless", "false"))) {
            options.addArguments("--headless=new");
        }
        driver = new ChromeDriver(options);
        wait = new WebDriverWait(driver, Duration.ofSeconds(20));

        driver.get(BASE_URL + "/login.html");
        visible(By.id("loginIdentifier")).sendKeys("admin.soc@carif.vn");
        visible(By.id("loginPassword")).sendKeys("123456");
        click(By.id("submitBtn"));
        wait.until(ExpectedConditions.urlContains("admin.html"));
        openInventoryTab();
    }

    @AfterClass(alwaysRun = true)
    public void close() {
        if (driver != null) driver.quit();
    }

    @Test(priority = 1, groups = "smoke")
    public void testCreateVehicle() {
        ((JavascriptExecutor) driver).executeScript("openProductModal();");
        visible(By.id("prodVinNumber"));
        setValue(By.id("prodVinNumber"), vin);
        wait.until(ExpectedConditions.presenceOfElementLocated(By.cssSelector("#prodVariantSelect option[value]")));
        new Select(driver.findElement(By.id("prodVariantSelect"))).selectByIndex(0);
        setValue(By.id("prodExtColor"), "Do Test");
        setValue(By.id("prodIntColor"), "Den Test");
        ((JavascriptExecutor) driver).executeAsyncScript(
                "var done = arguments[arguments.length - 1];"
                        + "saveProduct({ preventDefault: function() {} }).then(done).catch(done);");

        wait.until(ExpectedConditions.invisibilityOfElementLocated(By.id("modalProduct")));
        search(vin);
        Assert.assertTrue(row().getText().contains("AVAILABLE"));
    }

    @Test(priority = 2, dependsOnMethods = "testCreateVehicle")
    public void testReadVehicleAfterReload() {
        reload();
        search(vin);
        Assert.assertTrue(row().getText().contains("Do Test"), "Xe chưa được lưu vào MySQL");
    }

    @Test(priority = 3, dependsOnMethods = "testCreateVehicle")
    public void testUpdateStatus() {
        search(vin);
        new Select(row().findElement(By.tagName("select"))).selectByValue("RESERVED");
        wait.until(d -> d.findElement(By.tagName("body")).getText().contains("-> RESERVED"));

        reload();
        search(vin);
        String status = new Select(row().findElement(By.tagName("select")))
                .getFirstSelectedOption().getAttribute("value");
        Assert.assertEquals(status, "RESERVED");
    }

    @Test(priority = 4, dependsOnMethods = "testCreateVehicle")
    public void testDeleteVehicle() {
        search(vin);
        row().findElement(By.cssSelector("button.btn-delete-inv"));
        ((JavascriptExecutor) driver).executeScript("window.confirm = function() { return true; };");
        ((JavascriptExecutor) driver).executeAsyncScript(
                "var done = arguments[arguments.length - 1];"
                        + "deleteInventory(arguments[0]).then(done).catch(done);",
                vin);
        wait.until(ExpectedConditions.invisibilityOfElementLocated(rowLocator()));

        reload();
        search(vin);
        Assert.assertTrue(driver.findElements(rowLocator()).isEmpty(), "Xe vẫn còn trong MySQL");
    }

    private void openInventoryTab() {
        // Chờ dữ liệu từ backend tải xong rồi mới chuyển tab
        wait.until(ExpectedConditions.presenceOfElementLocated(By.cssSelector("#prodVariantSelect option[value]")));
        WebElement tab = driver.findElement(By.cssSelector("button[data-tab='inventory']"));
        ((JavascriptExecutor) driver).executeScript("arguments[0].click();", tab);
        visible(By.id("prodSearchInput"));
    }

    private void reload() {
        driver.navigate().refresh();
        openInventoryTab();
    }

    private void search(String text) {
        WebElement box = visible(By.id("prodSearchInput"));
        ((JavascriptExecutor) driver).executeScript(
                "arguments[0].value = arguments[1];"
                        + "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));",
                box, text);
    }

    private By rowLocator() {
        return By.xpath("//tbody[@id='productTableBody']/tr[contains(., '" + vin + "')]");
    }

    private WebElement row() {
        return visible(rowLocator());
    }

    private WebElement visible(By locator) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(locator));
    }

    private void setValue(By locator, String value) {
        WebElement element = visible(locator);
        ((JavascriptExecutor) driver).executeScript(
                "arguments[0].value = arguments[1];"
                        + "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));"
                        + "arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
                element, value);
    }

    private void click(By locator) {
        wait.until(ExpectedConditions.elementToBeClickable(locator)).click();
    }
}
