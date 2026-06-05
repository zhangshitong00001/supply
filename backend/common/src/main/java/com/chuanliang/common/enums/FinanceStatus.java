package com.chuanliang.common.enums;

import lombok.Getter;

/**
 * Represents the lifecycle status of a financial record within the
 * Chuanliang supply chain system.
 */
@Getter
public enum FinanceStatus {

    PENDING_ENTRY("待录入"),
    PENDING_REVIEW("待审核"),
    REVIEWED("审核完成"),
    INVOICED("已开票"),
    PAID_OR_COLLECTED("已收款/已付款"),
    COMPLETED("已完结");

    private final String description;

    FinanceStatus(String description) {
        this.description = description;
    }
}
