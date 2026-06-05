package com.chuanliang.finance.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "accounts_receivable", indexes = {
        @Index(name = "idx_ar_ar_no", columnList = "arNo"),
        @Index(name = "idx_ar_business_no", columnList = "businessNo"),
        @Index(name = "idx_ar_customer_id", columnList = "customerId"),
        @Index(name = "idx_ar_status", columnList = "status"),
        @Index(name = "idx_ar_fee_type", columnList = "feeType"),
        @Index(name = "idx_ar_invoice_no", columnList = "invoiceNo"),
        @Index(name = "idx_ar_created_at", columnList = "createdAt")
})
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class AccountsReceivable extends BaseEntity {

    @Column(length = 32, nullable = false)
    @jakarta.validation.constraints.NotNull
    private String businessNo;

    @Column(unique = true, length = 32)
    private String arNo;

    @Column(nullable = false)
    @jakarta.validation.constraints.NotNull
    private Long customerId;

    @Column(length = 50, nullable = false)
    @jakarta.validation.constraints.NotNull
    private String feeType;

    @Column(length = 500)
    private String feeDescription;

    @Column(precision = 15, scale = 2, nullable = false)
    @jakarta.validation.constraints.NotNull
    private BigDecimal amount;

    @Column(length = 10)
    @Builder.Default
    private String currency = "CNY";

    @Column(precision = 15, scale = 2)
    private BigDecimal contractPrice;

    @Column(precision = 15, scale = 2)
    private BigDecimal quotationPrice;

    @Column(length = 30)
    @Builder.Default
    private String status = "PENDING_ENTRY";

    @Column(length = 50)
    private String invoiceNo;

    @Column(columnDefinition = "TEXT")
    private String invoiceUrl;

    private LocalDateTime invoicedAt;

    private LocalDateTime collectedAt;

    @Column(precision = 15, scale = 2)
    @Builder.Default
    private BigDecimal collectedAmount = BigDecimal.ZERO;

    @Builder.Default
    private Boolean isCollectionCopy = false;

    private Long sourceApId;
}
