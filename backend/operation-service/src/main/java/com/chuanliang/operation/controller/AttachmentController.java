package com.chuanliang.operation.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.operation.service.AttachmentService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/attachments")
@RequiredArgsConstructor
@Slf4j
public class AttachmentController {

    private final AttachmentService attachmentService;

    @PostMapping("/upload")
    public ApiResponse<Map<String, Object>> upload(
            @RequestParam("file") MultipartFile file,
            @RequestParam String businessNo,
            @RequestParam(required = false) String category) {
        log.info("REST request to upload attachment: fileName={}, businessNo={}, category={}",
                file.getOriginalFilename(), businessNo, category);

        var attachment = attachmentService.uploadFile(file, businessNo, category, null);

        Map<String, Object> result = Map.of(
                "fileUrl", attachment.getFileUrl(),
                "fileName", attachment.getFileName(),
                "size", file.getSize(),
                "id", attachment.getId()
        );
        return ApiResponse.success(result);
    }

    @GetMapping("/{businessNo}")
    public ApiResponse<List<?>> listByBusinessNo(@PathVariable String businessNo) {
        log.info("REST request to list attachments: businessNo={}", businessNo);
        var attachments = attachmentService.listByBusinessNo(businessNo);
        return ApiResponse.success(attachments);
    }

    @DeleteMapping("/{id}")
    public ApiResponse<String> delete(@PathVariable Long id) {
        log.info("REST request to delete attachment: id={}", id);
        attachmentService.deleteAttachment(id);
        return ApiResponse.success("Attachment deleted successfully");
    }
}
