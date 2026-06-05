package com.chuanliang.common.exception;

import lombok.Getter;

/**
 * Custom runtime exception for business logic errors.
 * Carries an HTTP-style status code for use by the global exception handler.
 */
@Getter
public class BusinessException extends RuntimeException {

    private final int code;

    /**
     * Construct with both a status code and a message.
     */
    public BusinessException(int code, String message) {
        super(message);
        this.code = code;
    }

    /**
     * Construct with a message only; defaults the code to 400.
     */
    public BusinessException(String message) {
        super(message);
        this.code = 400;
    }
}
