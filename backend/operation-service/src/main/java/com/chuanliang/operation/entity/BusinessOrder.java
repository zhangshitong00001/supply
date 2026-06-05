package com.chuanliang.operation.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "business_order", indexes = {
        @Index(name = "idx_bo_customer_id", columnList = "customerId"),
        @Index(name = "idx_bo_status", columnList = "status"),
        @Index(name = "idx_bo_operator_id", columnList = "operatorId"),
        @Index(name = "idx_bo_created_at", columnList = "createdAt")
})
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class BusinessOrder extends BaseEntity {

    @Column(unique = true, length = 32, nullable = false)
    private String businessNo;

    private Long contractId;

    @Column(nullable = false)
    private Long customerId;

    @Column(columnDefinition = "TEXT")
    private String inquiryIds;

    private Long quotationId;

    @Column(length = 50)
    private String businessType;

    @Column(length = 500)
    private String productName;

    @Column(length = 500)
    private String productNameEn;

    @Column(length = 13)
    private String hsCode;

    private Integer quantity;

    @Column(length = 20)
    private String unit;

    @Column(precision = 10, scale = 3)
    private BigDecimal grossWeight;

    @Column(precision = 10, scale = 3)
    private BigDecimal netWeight;

    @Column(precision = 10, scale = 3)
    private BigDecimal volume;

    private Integer packageCount;

    @Column(length = 50)
    private String packageType;

    @Column(length = 50)
    private String containerType;

    @Column(length = 100)
    private String containerNo;

    @Column(length = 100)
    private String originCountry;

    @Column(length = 100)
    private String destinationCountry;

    @Column(length = 100)
    private String portOfLoading;

    @Column(length = 100)
    private String portOfDischarge;

    @Builder.Default
    private Boolean isAgentPurchase = false;

    @Builder.Default
    private Boolean needForeignExchange = false;

    @Builder.Default
    private Boolean needSalesInvoice = false;

    @Column(length = 50)
    @Builder.Default
    private String status = "CREATED";

    @Column(length = 100)
    @Builder.Default
    private String currentNode = "ORDER_CREATED";

    private Long operatorId;

    private LocalDateTime completedAt;

    @Builder.Default
    private Boolean isArchived = false;

    @Column(columnDefinition = "TEXT")
    private String remark;
}
