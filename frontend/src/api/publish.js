import request from "./request";

export function mockPublish(data) {
  return request.post("/api/publish/mock", data);
}

export function getPublishTasks(params) {
  return request.get("/api/publish/tasks", { params });
}

export function getWechatDraft(mediaId) {
  return request.get(`/api/wechat/draft/${mediaId}`);
}

export function publishContent(data) {
  return request.post("/api/publish", data);
}