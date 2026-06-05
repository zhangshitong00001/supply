package com.chuanliang.common.enums;

import lombok.Getter;

/**
 * Represents the lifecycle status of a business entity within the
 * Chuanliang supply chain system.
 */
@Getter
public enum BusinessStatus {

    CREATED("已创建"),
    IN_PROGRESS("进行中"),
    PENDING_CONFIRMATION("待确认"),
    COMPLETED("已完成"),
    ABNORMAL("异常"),
    ARCHIVED("已归档");

    private final String description;

    BusinessStatus(String description) {
        this.description = description;
    }
}
