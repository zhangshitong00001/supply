package com.chuanliang.inquiry.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;
import lombok.experimental.SuperBuilder;

import java.math.BigDecimal;
import java.time.LocalDate;

@Entity
@Table(name = "quotation", indexes = {
        @Index(name = "idx_quo_quotation_no", columnList = "quotationNo"),
        @Index(name = "idx_quo_customer_id", columnList = "customerId"),
        @Index(name = "idx_quo_status", columnList = "status"),
        @Index(name = "idx_quo_sales_id", columnList = "salesId"),
        @Index(name = "idx_quo_created_at", columnList = "createdAt")
})
@Data
@SuperBuilder
@NoArgsConstructor
@AllArgsConstructor
@EqualsAndHashCode(callSuper = true)
@ToString(callSuper = true)
public class Quotation extends BaseEntity {

    @Column(unique = true, length = 32, nullable = false)
    private String quotationNo;

    private Long customerId;

    @Column(columnDefinition = "TEXT")
    private String inquiryIds;

    @Column(precision = 15, scale = 2)
    private BigDecimal totalAmount;

    @Column(length = 10)
    @Builder.Default
    private String currency = "CNY";

    private LocalDate validUntil;

    @Column(length = 20)
    @Builder.Default
    private String status = "DRAFT";

    private Long salesId;

    @Column(columnDefinition = "TEXT")
    private String content;

    @Column(columnDefinition = "TEXT")
    private String fileUrl;
}
