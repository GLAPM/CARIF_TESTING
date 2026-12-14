package com.carif.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;
import java.time.LocalDate;

@Entity
@Table(name = "quotations")
public class QuotationEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "quote_code", nullable = false, unique = true, length = 50)
    private String quoteCode;

    @Column(name = "user_id")
    private Long userId;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_variant_id", nullable = false)
    private CarVariantEntity carVariant;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "car_3d_config_id")
    private Car3dConfigEntity car3dConfig;

    @Column(name = "created_by")
    private Long createdBy;

    @Column(name = "customer_name", nullable = false, length = 150)
    private String customerName;

    @Column(name = "customer_phone", length = 20)
    private String customerPhone;

    @Column(name = "province_code", nullable = false, length = 20)
    private String provinceCode = "TPHCM";

    @Column(name = "base_price_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal basePriceVnd;

    @Column(name = "registration_tax_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal registrationTaxVnd;

    @Column(name = "plate_fee_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal plateFeeVnd;

    @Column(name = "addons_total_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal addonsTotalVnd = BigDecimal.ZERO;

    @Column(name = "discount_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal discountVnd = BigDecimal.ZERO;

    @Column(name = "grand_total_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal grandTotalVnd;

    @Column(name = "status", nullable = false, length = 20)
    private String status = "SENT";

    @Column(name = "valid_until")
    private LocalDate validUntil;

    @Column(name = "created_at", nullable = false, updatable = false, insertable = false)
    private Instant createdAt;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getQuoteCode() { return quoteCode; }
    public void setQuoteCode(String quoteCode) { this.quoteCode = quoteCode; }
    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }
    public CarVariantEntity getCarVariant() { return carVariant; }
    public void setCarVariant(CarVariantEntity carVariant) { this.carVariant = carVariant; }
    public Car3dConfigEntity getCar3dConfig() { return car3dConfig; }
    public void setCar3dConfig(Car3dConfigEntity car3dConfig) { this.car3dConfig = car3dConfig; }
    public Long getCreatedBy() { return createdBy; }
    public void setCreatedBy(Long createdBy) { this.createdBy = createdBy; }
    public String getCustomerName() { return customerName; }
    public void setCustomerName(String customerName) { this.customerName = customerName; }
    public String getCustomerPhone() { return customerPhone; }
    public void setCustomerPhone(String customerPhone) { this.customerPhone = customerPhone; }
    public String getProvinceCode() { return provinceCode; }
    public void setProvinceCode(String provinceCode) { this.provinceCode = provinceCode; }
    public BigDecimal getBasePriceVnd() { return basePriceVnd; }
    public void setBasePriceVnd(BigDecimal basePriceVnd) { this.basePriceVnd = basePriceVnd; }
    public BigDecimal getRegistrationTaxVnd() { return registrationTaxVnd; }
    public void setRegistrationTaxVnd(BigDecimal registrationTaxVnd) { this.registrationTaxVnd = registrationTaxVnd; }
    public BigDecimal getPlateFeeVnd() { return plateFeeVnd; }
    public void setPlateFeeVnd(BigDecimal plateFeeVnd) { this.plateFeeVnd = plateFeeVnd; }
    public BigDecimal getAddonsTotalVnd() { return addonsTotalVnd; }
    public void setAddonsTotalVnd(BigDecimal addonsTotalVnd) { this.addonsTotalVnd = addonsTotalVnd; }
    public BigDecimal getDiscountVnd() { return discountVnd; }
    public void setDiscountVnd(BigDecimal discountVnd) { this.discountVnd = discountVnd; }
    public BigDecimal getGrandTotalVnd() { return grandTotalVnd; }
    public void setGrandTotalVnd(BigDecimal grandTotalVnd) { this.grandTotalVnd = grandTotalVnd; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public LocalDate getValidUntil() { return validUntil; }
    public void setValidUntil(LocalDate validUntil) { this.validUntil = validUntil; }
    public Instant getCreatedAt() { return createdAt; }
}
