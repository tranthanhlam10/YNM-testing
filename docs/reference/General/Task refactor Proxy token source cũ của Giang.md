# Task Refactor Proxy & Token Source cũ của Giang (YNMPDP-6024)

## 1. Tài liệu mô tả

- **Jira:** `https://jira.younetco.com/browse/YNMPDP-6024`
- **Wiki:** `https://wiki.younetco.com/pages/viewpage.action?pageId=278180061`
- **Test Plan & Design Rationale:**
  - [TestPlan_YNMPDP-6024_Refactor_Token_Management.md](../../../qa/test_plans/local/ynmpdp_6024_refactor_token_management/TestPlan_YNMPDP-6024_Refactor_Token_Management.md)
  - [TestCase_Design_Rationale_YNMPDP-6024.md](../../../qa/test_plans/local/ynmpdp_6024_refactor_token_management/TestCase_Design_Rationale_YNMPDP-6024.md)

---

## 2. Cách chạy & Kiểm tra

### Kubernetes (`crawler-testing`)

- **Deployment chính:** `fbgraph-auto-deploy-ynmpdp-6024-testing`
  - Link K8s Dashboard: `https://k8s.ynm.local/#/deployment/crawler-testing/fbgraph-auto-deploy-ynmpdp-6024-testing?namespace=crawler-testing`
- **Deployment liên quan:** `crawler-fb-testing-update-engagement-fb-post-social-trend`
- **Ghi chú ID:** `99906`

```bash
kubectl config use-context lamtt-k8s-local
kubectl get pods -n crawler-testing | grep fbgraph-auto-deploy-ynmpdp-6024-testing
```

**Biến môi trường cấu hình:**

```yaml
- name: CRAWLER_TYPE
  value: 'FB_GRAPHQL_API'
- name: COUNTRY
  value: 'VN'

- name: FB_API_ENDPOINT
  value: http://fbgraph-auto-deploy-ynmpdp-6024-testing.ynm.local
- name: FB_API_KEY
  value: LamTT-socialift
```

### Câu SQL query MySQL (dùng cho cả bảng Proxy và Token)

```sql
crawler_type LIKE "%FB%" AND status = "ACTIVE" AND country = "VN"
```

---

## 3. Những deployment cần lưu ý (Testing)

- `ynm-cl-fb-graph-engagement-by-crisis-imgs-testing`
- `crawler-fb-testing-update-engagement-page-fb-post-socialift`
- `crawler-fb-testing-update-engagement-group-fb-post-socialift`
- `crawler-fb-testing-update-engagement-user-fb-post-socialift`
- `crawler-fb-testing-update-engagement-fb-post-social-trend`
- `crawler-fb-testing-update-engagement-fb-post`

---

## 4. Những deployment cần check lại ở Staging

- K8s Search: `https://k8s.younetmedia.com/#/search?namespace=crawler-staging&q=fbgraph-staging`
- Danh sách deployment:
  - `crawler-fb-staging-update-engagement-page-fb-post-socialift`
  - `crawler-fb-staging-update-engagement-group-fb-post-socialift`
  - `crawler-fb-staging-update-engagement-user-fb-post-socialift`
  - `crawler-fb-staging-update-engagement-fb-post-social-trend`
  - `crawler-fb-staging-update-engagement-fb-post`
