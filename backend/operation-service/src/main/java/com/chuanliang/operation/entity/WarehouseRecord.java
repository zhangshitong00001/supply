package com.chuanliang.operation.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "warehouse_record")
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class WarehouseRecord extends BaseEntity {

    @Column(length = 32)
    private String businessNo;

    private Long warehouseId;

    @Column(length = 20)
    private String operationType;

    @Column(length = 500)
    private String productName;

    @Column(length = 13)
    private String hsCode;

    @Column(precision = 10, scale = 3)
    private BigDecimal quantity;

    @Column(length = 20)
    private String unit;

    @Column(precision = 10, scale = 3)
    private BigDecimal weight;

    @Column(precision = 10, scale = 3)
    private BigDecimal volume;

    private LocalDate inDate;

    private LocalDateTime outDate;

    private Integer storageDays;

    @Column(precision = 15, scale = 2)
    private BigDecimal inboundFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal outboundFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal storageFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal labelingFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal palletFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal otherFee;

    @Column(precision = 15, scale = 2)
    private BigDecimal totalFee;

    @Column(length = 10)
    private String currency;
}
