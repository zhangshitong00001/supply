package com.chuanliang.inquiry.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDate;

@Entity
@Table(name = "sales_contract", indexes = {
        @Index(name = "idx_sc_contract_no", columnList = "contractNo"),
        @Index(name = "idx_sc_customer_id", columnList = "customerId"),
        @Index(name = "idx_sc_quotation_id", columnList = "quotationId"),
        @Index(name = "idx_sc_status", columnList = "status"),
        @Index(name = "idx_sc_created_at", columnList = "createdAt")
})
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class SalesContract extends BaseEntity {

    @Column(unique = true, length = 32, nullable = false)
    private String contractNo;

    private Long quotationId;

    @Column(nullable = false)
    @jakarta.validation.constraints.NotNull
    private Long customerId;

    @Column(precision = 15, scale = 2)
    private BigDecimal contractAmount;

    @Column(length = 10)
    @Builder.Default
    private String currency = "CNY";

    private LocalDate signDate;

    private LocalDate effectiveDate;

    private LocalDate expiryDate;

    @Column(columnDefinition = "TEXT")
    private String businessScope;

    @Column(length = 20)
    @Builder.Default
    private String status = "DRAFT";

    @Column(columnDefinition = "TEXT")
    private String contractFileUrl;
}
