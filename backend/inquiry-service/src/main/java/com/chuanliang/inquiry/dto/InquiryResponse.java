package com.chuanliang.inquiry.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class InquiryResponse {

    private Long id;

    private String inquiryNo;

    private Long customerId;

    private String inquiryType;

    private String hsCode;

    private String productName;

    private String productNameEn;

    private String originCountry;

    private String destinationCountry;

    private BigDecimal volume;

    private BigDecimal weight;

    private Integer quantity;

    private Integer packageCount;

    private String transportMode;

    private String portOfLoading;

    private String portOfDischarge;

    private String status;

    private Long salesId;

    private String remark;

    private LocalDateTime createdAt;

    private LocalDateTime updatedAt;
}
