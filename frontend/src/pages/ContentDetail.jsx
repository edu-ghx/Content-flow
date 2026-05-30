import { useEffect, useState } from "react";
import {
  Button,
  Card,
  Checkbox,
  Col,
  Divider,
  message,
  Row,
  Space,
  Tag,
  Typography,
} from "antd";
import { useParams } from "react-router-dom";
import { getContentDetail } from "../api/content";
import { adaptContent } from "../api/adapt";
import { mockPublish } from "../api/publish";

const { Paragraph } = Typography;

const platformOptions = [
  { label: "公众号", value: "wechat" },
  { label: "知乎", value: "zhihu" },
  { label: "B站", value: "bilibili" },
  { label: "小红书", value: "xiaohongshu" },
];

function ContentDetail() {
  const { id } = useParams();

  const [content, setContent] = useState(null);
  const [platforms, setPlatforms] = useState(["wechat", "zhihu", "bilibili", "xiaohongshu"]);
  const [adaptResults, setAdaptResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [publishingId, setPublishingId] = useState(null);

  const loadContent = async () => {
    try {
      const result = await getContentDetail(id);
      setContent(result);
    } catch (error) {
      message.error("内容详情加载失败");
    }
  };

  useEffect(() => {
    loadContent();
  }, [id]);

  const handleAdapt = async () => {
    try {
      setLoading(true);
      const result = await adaptContent({
        content_id: Number(id),
        platforms,
      });
      setAdaptResults(result);
      message.success("平台适配完成");
    } catch (error) {
      message.error("平台适配失败");
    } finally {
      setLoading(false);
    }
  };

  const handleMockPublish = async (platformContentId) => {
    try {
      setPublishingId(platformContentId);
      const result = await mockPublish({
        platform_content_id: platformContentId,
      });
      message.success(`模拟发布成功：${result.platform}`);
    } catch (error) {
      message.error("模拟发布失败");
    } finally {
      setPublishingId(null);
    }
  };

  if (!content) {
    return <div className="page">加载中...</div>;
  }

  return (
    <div className="page">
      <div className="page-title">内容详情</div>

      <Card title="原始内容">
        <h2>{content.title}</h2>
        {content.tags && <Tag color="blue">{content.tags}</Tag>}
        <Divider />
        <Paragraph className="content-preview">{content.body}</Paragraph>
      </Card>

      <Card title="选择平台并生成适配内容" style={{ marginTop: 20 }}>
        <Space direction="vertical" size="middle">
          <Checkbox.Group
            options={platformOptions}
            value={platforms}
            onChange={setPlatforms}
          />

          <Button type="primary" loading={loading} onClick={handleAdapt}>
            生成多平台内容
          </Button>
        </Space>
      </Card>

      {adaptResults.length > 0 && (
        <div style={{ marginTop: 20 }}>
          <div className="page-title">适配结果</div>

          <Row gutter={[16, 16]}>
            {adaptResults.map((item) => (
              <Col span={12} key={item.id}>
                <Card
                  title={
                    <Space>
                      <span>{item.platform}</span>
                      <Tag color="green">{item.style_score} 分</Tag>
                    </Space>
                  }
                  extra={
                    <Button
                      type="primary"
                      size="small"
                      loading={publishingId === item.id}
                      onClick={() => handleMockPublish(item.id)}
                    >
                      模拟发布
                    </Button>
                  }
                >
                  <h3>{item.adapted_title}</h3>
                  <Divider />
                  <Paragraph className="content-preview">
                    {item.adapted_body}
                  </Paragraph>
                  {item.adapted_tags && <Tag>{item.adapted_tags}</Tag>}
                </Card>
              </Col>
            ))}
          </Row>
        </div>
      )}
    </div>
  );
}

export default ContentDetail;