package com.chuanliang.inquiry.dto;

import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDate;

@Data
public class QuotationCreateRequest {

    private Long customerId;

    private String inquiryNo;

    private BigDecimal totalAmount;

    private String currency;

    private LocalDate validUntil;

    private String content;

    private Long salesId;
}
