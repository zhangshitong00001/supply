package com.chuanliang.inquiry.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;

@Entity
@Table(name = "inquiry_order", indexes = {
        @Index(name = "idx_io_inquiry_no", columnList = "inquiryNo"),
        @Index(name = "idx_io_customer_id", columnList = "customerId"),
        @Index(name = "idx_io_status", columnList = "status"),
        @Index(name = "idx_io_sales_id", columnList = "salesId"),
        @Index(name = "idx_io_created_at", columnList = "createdAt")
})
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class InquiryOrder extends BaseEntity {

    @Column(unique = true, length = 32, nullable = false)
    private String inquiryNo;

    @Column(nullable = false)
    @jakarta.validation.constraints.NotNull
    private Long customerId;

    @Column(length = 20)
    private String inquiryType;

    @Column(length = 13)
    private String hsCode;

    @Column(length = 500)
    private String productName;

    @Column(length = 500)
    private String productNameEn;

    @Column(length = 100)
    private String originCountry;

    @Column(length = 100)
    private String destinationCountry;

    @Column(precision = 10, scale = 3)
    private BigDecimal volume;

    @Column(precision = 10, scale = 3)
    private BigDecimal weight;

    private Integer quantity;

    private Integer packageCount;

    @Column(length = 50)
    private String transportMode;

    @Column(length = 100)
    private String portOfLoading;

    @Column(length = 100)
    private String portOfDischarge;

    @Column(length = 20)
    @Builder.Default
    private String status = "PENDING";

    private Long salesId;

    @Column(columnDefinition = "TEXT")
    private String remark;
}
