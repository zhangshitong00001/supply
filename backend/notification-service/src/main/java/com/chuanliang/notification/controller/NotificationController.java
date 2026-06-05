package com.chuanliang.notification.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.notification.entity.Notification;
import com.chuanliang.notification.repository.NotificationRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.web.bind.annotation.*;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/notifications")
@RequiredArgsConstructor
public class NotificationController {

    private final NotificationRepository notificationRepository;

    @PostMapping("/send")
    public ApiResponse<Notification> sendNotification(@RequestBody Notification notification) {
        log.info("POST /api/v1/notifications/send - Sending notification: channel={}, recipientId={}",
                notification.getNotifyChannel(), notification.getRecipientId());
        notification.setIsSent(true);
        notification.setSentAt(LocalDateTime.now());
        notification.setIsRead(false);
        Notification saved = notificationRepository.save(notification);
        log.info("Notification sent successfully: id={}", saved.getId());
        return ApiResponse.success(saved);
    }

    @GetMapping
    public ApiResponse<List<Notification>> listByRecipient(
            @RequestParam Long recipientId,
            @RequestParam(defaultValue = "false") Boolean unreadOnly) {
        log.info("GET /api/v1/notifications - Listing notifications: recipientId={}, unreadOnly={}", recipientId, unreadOnly);
        List<Notification> notifications;
        if (unreadOnly) {
            notifications = notificationRepository.findByRecipientIdAndIsReadFalse(
                    recipientId, Sort.by(Sort.Direction.DESC, "createdAt"));
        } else {
            notifications = notificationRepository.findAll(Sort.by(Sort.Direction.DESC, "createdAt"));
        }
        return ApiResponse.success(notifications);
    }

    @PutMapping("/{id}/read")
    public ApiResponse<Notification> markAsRead(@PathVariable Long id) {
        log.info("PUT /api/v1/notifications/{}/read - Marking as read", id);
        Notification notification = notificationRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Notification not found: " + id));
        notification.setIsRead(true);
        notification.setReadAt(LocalDateTime.now());
        Notification updated = notificationRepository.save(notification);
        return ApiResponse.success(updated);
    }

    @PostMapping("/wechat-work/cost-confirm")
    public ApiResponse<Map<String, Object>> sendCostConfirmation(@RequestBody Map<String, Object> body) {
        log.info("POST /api/v1/notifications/wechat-work/cost-confirm - Sending WeChat Work cost confirmation: {}", body);
        return ApiResponse.success(Map.of(
                "status", "sent",
                "message", "企业微信成本确认通知已发送"
        ));
    }

    @GetMapping("/batch-status")
    public ApiResponse<List<Notification>> batchStatus(@RequestParam List<Long> ids) {
        log.info("GET /api/v1/notifications/batch-status - Batch status for ids: {}", ids);
        List<Notification> notifications = notificationRepository.findAllById(ids);
        return ApiResponse.success(notifications);
    }
}
