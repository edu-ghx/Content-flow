import request from "./request";

export function adaptContent(data) {
  return request.post("/api/adapt", data);
}
