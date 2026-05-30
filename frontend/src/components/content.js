import request from "./request";

export function createContent(data) {
  return request.post("/api/contents", data);
}

export function getContents(params) {
  return request.get("/api/contents", { params });
}

export function getContentDetail(id) {
  return request.get(`/api/contents/${id}`);
}