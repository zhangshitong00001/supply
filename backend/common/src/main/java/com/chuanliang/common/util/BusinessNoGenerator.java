package com.chuanliang.common.util;

import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Component;

import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.concurrent.atomic.AtomicInteger;

/**
 * Generates unique business numbers for documents and records
 * in the Chuanliang supply chain system.
 *
 * <p>Format: {@code CL + yyyyMMdd + 6-digit sequence + 2-char type code}
 * <p>Example: {@code CL20240604000001PO} (purchase order created on 2024-06-04)
 *
 * <p>The sequence resets daily. Thread safety is ensured via {@link AtomicInteger}.
 */
@Slf4j
@Component
public class BusinessNoGenerator {

    private static final DateTimeFormatter DATE_FORMAT = DateTimeFormatter.ofPattern("yyyyMMdd");
    private static final int SEQUENCE_LENGTH = 6;
    private static final String PREFIX = "CL";

    private volatile String currentDate;
    private final AtomicInteger sequence = new AtomicInteger(0);

    /**
     * Generate a new business number for the given type code.
     *
     * @param typeCode a 2-character abbreviation representing the document type
     *                 (e.g., "PO" for purchase order, "SO" for sales order)
     * @return a unique business number string
     */
    public String generateBusinessNo(String typeCode) {
        String today = LocalDate.now().format(DATE_FORMAT);
        resetSequenceIfNewDay(today);

        int seq = sequence.incrementAndGet();
        String sequencePart = String.format("%0" + SEQUENCE_LENGTH + "d", seq);

        String businessNo = PREFIX + today + sequencePart + typeCode;
        log.debug("Generated business number: {}", businessNo);
        return businessNo;
    }

    /**
     * Reset the sequence counter to 0 when the date changes.
     * Uses a simple synchronized check to avoid race conditions during the reset.
     */
    private synchronized void resetSequenceIfNewDay(String today) {
        if (!today.equals(currentDate)) {
            currentDate = today;
            sequence.set(0);
            log.debug("Business number sequence reset for date: {}", today);
        }
    }
}
