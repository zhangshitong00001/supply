package com.chuanliang.customer.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;

import java.math.BigDecimal;
import java.time.LocalDate;

@Data
@EqualsAndHashCode(callSuper = true)
@NoArgsConstructor
@AllArgsConstructor
@Builder
@Entity
@Table(name = "customer_finance")
public class CustomerFinance extends BaseEntity {

    @Column(name = "customer_id", nullable = false)
    private Long customerId;

    @Column(name = "invoice_title", length = 255)
    private String invoiceTitle;

    @Column(name = "tax_no", length = 64)
    private String taxNo;

    @Column(name = "bank_name", length = 255)
    private String bankName;

    @Column(name = "bank_account", length = 64)
    private String bankAccount;

    @Column(name = "contract_validity")
    private LocalDate contractValidity;

    @Column(name = "credit_limit", precision = 18, scale = 2)
    private BigDecimal creditLimit;

    @Column(name = "release_permission")
    private Boolean releasePermission;
}
