package com.chuanliang.inquiry.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class InquiryCreateRequest {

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

    private Long salesId;

    private String remark;
}
