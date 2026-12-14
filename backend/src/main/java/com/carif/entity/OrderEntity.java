package com.carif.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;

@Entity
@Table(name = "orders")
public class OrderEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "order_code", nullable = false, unique = true, length = 50)
    private String orderCode;

    @Column(name = "user_id")
    private Long userId;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "vehicle_inventory_id", nullable = false)
    private VehicleInventoryEntity vehicleInventory;

    @Column(name = "quotation_id")
    private Long quotationId;

    @Column(name = "processed_by")
    private Long processedBy;

    @Column(name = "customer_name", nullable = false, length = 150)
    private String customerName;

    @Column(name = "customer_phone", nullable = false, length = 20)
    private String customerPhone;

    @Column(name = "customer_email", nullable = false, length = 150)
    private String customerEmail;

    @Column(name = "customer_id_card", length = 30)
    private String customerIdCard;

    @Column(name = "customer_address", length = 255)
    private String customerAddress;

    @Column(name = "payment_type", nullable = false, length = 20)
    private String paymentType = "DEPOSIT";

    @Column(name = "total_price_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal totalPriceVnd;

    @Column(name = "deposit_amount_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal depositAmountVnd;

    @Column(name = "paid_amount_vnd", nullable = false, precision = 15, scale = 2)
    private BigDecimal paidAmountVnd = BigDecimal.ZERO;

    @Column(name = "payment_method", nullable = false, length = 30)
    private String paymentMethod;

    @Column(name = "payment_status", nullable = false, length = 20)
    private String paymentStatus = "PENDING";

    @Column(name = "delivery_status", nullable = false, length = 20)
    private String deliveryStatus = "PENDING";

    @Column(name = "transaction_ref", length = 100)
    private String transactionRef;

    @Column(name = "notes", columnDefinition = "text")
    private String notes;

    @Column(name = "created_at", nullable = false, updatable = false, insertable = false)
    private Instant createdAt;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getOrderCode() { return orderCode; }
    public void setOrderCode(String orderCode) { this.orderCode = orderCode; }
    public Long getUserId() { return userId; }
    public void setUserId(Long userId) { this.userId = userId; }
    public VehicleInventoryEntity getVehicleInventory() { return vehicleInventory; }
    public void setVehicleInventory(VehicleInventoryEntity vehicleInventory) { this.vehicleInventory = vehicleInventory; }
    public Long getQuotationId() { return quotationId; }
    public void setQuotationId(Long quotationId) { this.quotationId = quotationId; }
    public Long getProcessedBy() { return processedBy; }
    public void setProcessedBy(Long processedBy) { this.processedBy = processedBy; }
    public String getCustomerName() { return customerName; }
    public void setCustomerName(String customerName) { this.customerName = customerName; }
    public String getCustomerPhone() { return customerPhone; }
    public void setCustomerPhone(String customerPhone) { this.customerPhone = customerPhone; }
    public String getCustomerEmail() { return customerEmail; }
    public void setCustomerEmail(String customerEmail) { this.customerEmail = customerEmail; }
    public String getCustomerIdCard() { return customerIdCard; }
    public void setCustomerIdCard(String customerIdCard) { this.customerIdCard = customerIdCard; }
    public String getCustomerAddress() { return customerAddress; }
    public void setCustomerAddress(String customerAddress) { this.customerAddress = customerAddress; }
    public String getPaymentType() { return paymentType; }
    public void setPaymentType(String paymentType) { this.paymentType = paymentType; }
    public BigDecimal getTotalPriceVnd() { return totalPriceVnd; }
    public void setTotalPriceVnd(BigDecimal totalPriceVnd) { this.totalPriceVnd = totalPriceVnd; }
    public BigDecimal getDepositAmountVnd() { return depositAmountVnd; }
    public void setDepositAmountVnd(BigDecimal depositAmountVnd) { this.depositAmountVnd = depositAmountVnd; }
    public BigDecimal getPaidAmountVnd() { return paidAmountVnd; }
    public void setPaidAmountVnd(BigDecimal paidAmountVnd) { this.paidAmountVnd = paidAmountVnd; }
    public String getPaymentMethod() { return paymentMethod; }
    public void setPaymentMethod(String paymentMethod) { this.paymentMethod = paymentMethod; }
    public String getPaymentStatus() { return paymentStatus; }
    public void setPaymentStatus(String paymentStatus) { this.paymentStatus = paymentStatus; }
    public String getDeliveryStatus() { return deliveryStatus; }
    public void setDeliveryStatus(String deliveryStatus) { this.deliveryStatus = deliveryStatus; }
    public String getTransactionRef() { return transactionRef; }
    public void setTransactionRef(String transactionRef) { this.transactionRef = transactionRef; }
    public String getNotes() { return notes; }
    public void setNotes(String notes) { this.notes = notes; }
    public Instant getCreatedAt() { return createdAt; }
}
