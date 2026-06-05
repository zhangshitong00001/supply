package com.chuanliang.finance.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDate;

@Entity
@Table(name = "foreign_exchange", indexes = {
        @Index(name = "idx_fx_business_no", columnList = "businessNo"),
        @Index(name = "idx_fx_status", columnList = "status"),
        @Index(name = "idx_fx_exchange_date", columnList = "exchangeDate"),
        @Index(name = "idx_fx_created_at", columnList = "createdAt")
})
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class ForeignExchange extends BaseEntity {

    @Column(length = 32, nullable = false)
    private String businessNo;

    @Column(length = 30)
    private String exchangeType;

    @Column(precision = 15, scale = 2)
    private BigDecimal foreignAmount;

    @Column(length = 10)
    private String foreignCurrency;

    @Column(precision = 10, scale = 6)
    private BigDecimal exchangeRate;

    @Column(precision = 15, scale = 2)
    private BigDecimal cnyAmount;

    @Column(length = 100)
    private String bankReference;

    private LocalDate exchangeDate;

    @Column(length = 20)
    @Builder.Default
    private String status = "PENDING";
}
