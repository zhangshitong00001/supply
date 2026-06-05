package com.chuanliang.finance.service;

import com.chuanliang.finance.entity.AccountsPayable;
import com.chuanliang.finance.entity.AccountsReceivable;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;
import java.util.List;

/**
 * Aggregated settlement view for a business order.
 */
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class SettlementResponse {

    private String businessNo;
    private List<AccountsReceivable> receivables;
    private List<AccountsPayable> payables;
    private BigDecimal totalReceivable;
    private BigDecimal totalPayable;
    private BigDecimal balance;
    private int receivableCount;
    private int payableCount;
}
