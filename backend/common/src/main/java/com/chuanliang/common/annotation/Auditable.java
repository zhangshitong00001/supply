package com.chuanliang.common.annotation;

import java.lang.annotation.Documented;
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;

/**
 * Marker annotation for methods that should be audited by the audit aspect.
 *
 * <p>Usage:
 * <pre>{@code
 * @Auditable(action = "CREATE", targetType = "PURCHASE_ORDER")
 * public void createPurchaseOrder(PurchaseOrderDto dto) { ... }
 * }</pre>
 */
@Documented
@Target(ElementType.METHOD)
@Retention(RetentionPolicy.RUNTIME)
public @interface Auditable {

    /**
     * The action being performed (e.g., "CREATE", "UPDATE", "DELETE", "APPROVE").
     */
    String action() default "";

    /**
     * The type of the target entity being acted upon
     * (e.g., "PURCHASE_ORDER", "SALES_ORDER", "INVOICE").
     */
    String targetType() default "";
}
