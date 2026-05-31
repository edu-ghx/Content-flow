import { useEffect, useState } from "react";
import {
  Button,
  Card,
  Checkbox,
  Col,
  Divider,
  Empty,
  message,
  Modal,
    Row,
  Select,
  Space,
  Tag,
  Typography,
} from "antd";
import { ThunderboltOutlined, ToolOutlined } from "@ant-design/icons";
import { useParams } from "react-router-dom";
import { getContentDetail } from "../api/content";
import { adaptContent, adaptContentWithAI } from "../api/adapt";
import { publishContent } from "../api/publish";

const { Paragraph, Text } = Typography;

const platformOptions = [
  { label: "公众号", value: "wechat" },
  { label: "知乎", value: "zhihu" },
  { label: "B站", value: "bilibili" },
  { label: "小红书", value: "xiaohongshu" },
];

const platformNameMap = {
  wechat: "公众号",
  zhihu: "知乎",
  bilibili: "B站",
  xiaohongshu: "小红书",
};

const platformColorMap = {
  wechat: "green",
  zhihu: "blue",
  bilibili: "geekblue",
  xiaohongshu: "magenta",
};

function ContentDetail() {
  const { id } = useParams();

  const [content, setContent] = useState(null);
  const [platforms, setPlatforms] = useState([
    "wechat",
    "zhihu",
    "bilibili",
    "xiaohongshu",
  ]);
  const [adaptResults, setAdaptResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [aiLoading, setAiLoading] = useState(false);
  const [publishingId, setPublishingId] = useState(null);
  const [publishModalOpen, setPublishModalOpen] = useState(false);
  const [selectedPlatformContent, setSelectedPlatformContent] = useState(null);
  const [publishMode, setPublishMode] = useState("mock");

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
      message.success("规则模板适配完成");
    } catch (error) {
      message.error("平台适配失败");
    } finally {
      setLoading(false);
    }
  };

  const handleAIAdapt = async () => {
    try {
      setAiLoading(true);
      const result = await adaptContentWithAI({
        content_id: Number(id),
        platforms,
      });
      setAdaptResults(result);
      message.success("AI 智能适配完成");
    } catch (error) {
      console.error("AI adapt error:", error);
      message.error("AI 智能适配失败");
    } finally {
      setAiLoading(false);
    }
  };

  const openPublishModal = (platformContent) => {
  setSelectedPlatformContent(platformContent);
  setPublishMode("mock");
  setPublishModalOpen(true);
};

const handlePublish = async () => {
  if (!selectedPlatformContent) {
    return;
  }

  try {
    setPublishingId(selectedPlatformContent.id);

    const result = await publishContent({
      platform_content_id: selectedPlatformContent.id,
      publish_mode: publishMode,
    });

    if (result.status === "success") {
      message.success(
        `${platformNameMap[result.platform] || result.platform} 发布任务完成`
      );
    } else {
      message.warning(result.error_msg || "发布任务未完成");
    }

    setPublishModalOpen(false);
    setSelectedPlatformContent(null);
  } catch (error) {
    console.error("Publish error:", error);
    message.error("发布失败");
  } finally {
    setPublishingId(null);
  }
};

  if (!content) {
    return <div className="page">加载中...</div>;
  }

  return (
    <div className="page detail-page">
      <div className="page-header">
        <div>
          <div className="page-title">内容详情</div>
          <div className="page-subtitle">
            查看原始内容，并生成适合不同平台的发布版本
          </div>
        </div>
      </div>

      <Card className="section-card" title="原始内容">
        <h2 className="source-title">{content.title}</h2>

        <Space wrap>
          <Tag color="blue">{content.status}</Tag>
          {content.tags &&
            content.tags.split(",").map((tag) => (
              <Tag key={tag}>{tag.trim()}</Tag>
            ))}
        </Space>

        <Divider />

        <Paragraph className="content-preview source-body">
          {content.body}
        </Paragraph>
      </Card>

      <Card className="section-card" title="选择平台并生成适配内容">
        <div className="action-panel">
          <div>
            <Text strong>目标平台</Text>
            <div className="platform-checkboxes">
              <Checkbox.Group
                options={platformOptions}
                value={platforms}
                onChange={setPlatforms}
              />
            </div>
          </div>

          <Space wrap>
            <Button
              icon={<ToolOutlined />}
              loading={loading}
              onClick={handleAdapt}
            >
              规则模板适配
            </Button>

            <Button
              type="primary"
              icon={<ThunderboltOutlined />}
              loading={aiLoading}
              onClick={handleAIAdapt}
            >
              AI 智能适配
            </Button>
          </Space>
        </div>
      </Card>

      <div className="result-section">
        <div className="page-title">适配结果</div>

        {adaptResults.length === 0 ? (
          <Card className="section-card">
            <Empty description="请选择平台并生成适配内容" />
          </Card>
        ) : (
          <Row gutter={[20, 20]}>
            {adaptResults.map((item) => (
              <Col xs={24} lg={12} key={item.id}>
                <Card
                  className="platform-card"
                  title={
                    <Space>
                      <Tag color={platformColorMap[item.platform] || "default"}>
                        {platformNameMap[item.platform] || item.platform}
                      </Tag>
                      <Tag color="green">{item.style_score} 分</Tag>
                    </Space>
                  }
                  extra={
                   <Button
                        type="primary"
                        size="small"
                        loading={publishingId === item.id}
                        onClick={() => openPublishModal(item)}
                    >
  发布
</Button>
                  }
                >
                  <h3 className="platform-title">{item.adapted_title}</h3>

                  <Divider />

                  <div className="platform-body">
                    {item.adapted_body}
                  </div>

                  <Divider />

                  <Space wrap>
                    <Tag color="default">{item.style}</Tag>
                    {item.adapted_tags && (
                      <Tag color="blue">{item.adapted_tags}</Tag>
                    )}
                  </Space>
                </Card>
              </Col>
            ))}
          </Row>
        )}
          </div>
          
          <Modal
  title="选择发布模式"
  open={publishModalOpen}
  onOk={handlePublish}
  onCancel={() => {
    setPublishModalOpen(false);
    setSelectedPlatformContent(null);
  }}
  okText="确认发布"
  cancelText="取消"
  confirmLoading={publishingId === selectedPlatformContent?.id}
>
  <Space direction="vertical" style={{ width: "100%" }} size="middle">
    <div>
      <div style={{ marginBottom: 8, fontWeight: 600 }}>目标平台</div>
      <Tag color={platformColorMap[selectedPlatformContent?.platform] || "default"}>
        {platformNameMap[selectedPlatformContent?.platform] ||
          selectedPlatformContent?.platform}
      </Tag>
    </div>

    <div>
      <div style={{ marginBottom: 8, fontWeight: 600 }}>发布模式</div>
      <Select
        value={publishMode}
        onChange={setPublishMode}
        style={{ width: "100%" }}
        options={[
          {
            value: "mock",
            label: "模拟发布：生成模拟发布结果，适合 Demo 演示",
          },
          {
            value: "assisted",
            label: "半自动发布：生成平台创作入口，用户手动确认发布",
          },
          {
            value: "official",
            label: "官方 API 发布：预留真实平台接口",
          },
        ]}
      />
    </div>

    <div style={{ color: "#6b7280", lineHeight: 1.7 }}>
      当前系统采用混合发布引擎。对于开放接口明确的平台，可扩展官方 API 发布；
      对于暂不适合直接自动发布的平台，可使用半自动发布；开发时为节省token，也保留了使用模拟发布兜底。
    </div>
  </Space>
</Modal>
    </div>
  );
}

export default ContentDetail;