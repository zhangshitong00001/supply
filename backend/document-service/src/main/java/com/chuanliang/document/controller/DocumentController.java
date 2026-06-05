package com.chuanliang.document.controller;

import com.chuanliang.common.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/documents")
@RequiredArgsConstructor
public class DocumentController {

    @PostMapping("/upload")
    public ApiResponse<Map<String, Object>> upload(
            @RequestParam MultipartFile file,
            @RequestParam String businessNo,
            @RequestParam(required = false) String category) {
        log.info("POST /api/v1/documents/upload - Uploading file: {}, businessNo={}, category={}",
                file.getOriginalFilename(), businessNo, category);
        Map<String, Object> result = Map.of(
                "fileUrl", "/files/" + businessNo + "/" + file.getOriginalFilename(),
                "fileName", file.getOriginalFilename(),
                "size", file.getSize(),
                "category", category != null ? category : "general"
        );
        return ApiResponse.success(result);
    }

    @GetMapping("/{businessNo}")
    public ApiResponse<List<Map<String, Object>>> listByBusiness(@PathVariable String businessNo) {
        log.info("GET /api/v1/documents/{} - Listing documents by business", businessNo);
        return ApiResponse.success(List.of());
    }

    @DeleteMapping("/{id}")
    public ApiResponse<Map<String, String>> delete(@PathVariable Long id) {
        log.info("DELETE /api/v1/documents/{} - Deleting document", id);
        return ApiResponse.success(Map.of("status", "deleted", "id", String.valueOf(id)));
    }

    @PostMapping("/parse-excel")
    public ApiResponse<Map<String, Object>> parseExcel(
            @RequestParam MultipartFile file,
            @RequestParam String templateType) {
        log.info("POST /api/v1/documents/parse-excel - Parsing Excel: {}, templateType={}",
                file.getOriginalFilename(), templateType);
        return ApiResponse.success(Map.of(
                "message", "Excel解析功能开发中",
                "data", List.of()
        ));
    }

    @PostMapping("/archive/{businessNo}")
    public ApiResponse<Map<String, String>> archiveBusiness(@PathVariable String businessNo) {
        log.info("POST /api/v1/documents/archive/{} - Archiving business documents", businessNo);
        return ApiResponse.success(Map.of(
                "status", "archived",
                "businessNo", businessNo,
                "message", "归档成功"
        ));
    }

    @PostMapping("/export-pdfs")
    public ApiResponse<Map<String, Object>> exportPdfs(@RequestBody List<String> businessNos) {
        log.info("POST /api/v1/documents/export-pdfs - Exporting PDFs for: {}", businessNos);
        return ApiResponse.success(Map.of(
                "message", "PDF导出任务已提交",
                "businessNos", businessNos,
                "status", "PENDING"
        ));
    }
}
