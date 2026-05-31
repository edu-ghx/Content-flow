import { useEffect, useState } from "react";
import { Button, Card, message, Modal, Table, Tag } from "antd";
import { getPublishTasks, getWechatDraft } from "../api/publish";
function fixMojibakeText(value) {
  if (typeof value !== "string") {
    return value;
  }

  // 已经有正常中文，直接返回
  if (/[\u4e00-\u9fa5]/.test(value)) {
    return value;
  }

  try {
    // 修复 å°ç« 这类 UTF-8 被 Latin1 误读的问题
    const bytes = Uint8Array.from(value, (char) => char.charCodeAt(0));
    const decoded = new TextDecoder("utf-8").decode(bytes);

    if (/[\u4e00-\u9fa5]/.test(decoded)) {
      return decoded;
    }
  } catch {
    return value;
  }

  return value;
}

function fixWechatDraftData(data) {
  if (!data) return data;

  return {
    ...data,
    news_item: data.news_item?.map((item) => ({
      ...item,
      title: fixMojibakeText(item.title),
      author: fixMojibakeText(item.author),
      digest: fixMojibakeText(item.digest),
      content: fixMojibakeText(item.content),
    })),
  };
}


function PublishTasks() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [draftModalOpen, setDraftModalOpen] = useState(false);
    const [draftDetail, setDraftDetail] = useState(null);
    
    const extractWechatMediaId = (resultUrl) => {
  if (!resultUrl || !resultUrl.startsWith("wechat_draft_media_id:")) {
    return null;
  }
  return resultUrl.replace("wechat_draft_media_id:", "");
};

const handleViewWechatDraft = async (record) => {
  const mediaId = extractWechatMediaId(record.result_url);

  if (!mediaId) {
    message.warning("当前记录不是微信公众号草稿");
    return;
  }

  try {
    const result = await getWechatDraft(mediaId);
    setDraftDetail(fixWechatDraftData(result));
    setDraftModalOpen(true);
  } catch (error) {
    message.error("查询微信草稿失败");
  }
};

  const loadTasks = async () => {
    try {
      setLoading(true);
      const result = await getPublishTasks({ skip: 0, limit: 50 });
      setTasks(result);
    } catch (error) {
      message.error("发布记录加载失败");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTasks();
  }, []);

  const columns = [
    {
      title: "ID",
      dataIndex: "id",
      width: 80,
      },
    
    {
      title: "平台",
      dataIndex: "platform",
      render: (value) => <Tag color="blue">{value}</Tag>,
    },
    {
      title: "状态",
      dataIndex: "status",
      render: (value) => (
        <Tag color={value === "success" ? "green" : "red"}>{value}</Tag>
      ),
    },
    {
  title: "发布类型",
  dataIndex: "publish_type",
  width: 140,
  render: (value) => <span style={{ whiteSpace: "nowrap" }}>{value}</span>,
  onHeaderCell: () => ({
    style: {
      whiteSpace: "nowrap",
    },
  }),
},
    {
  title: "结果链接",
  dataIndex: "result_url",
  width: 420,
  render: (value) =>
    value ? (
      <div
        style={{
          maxWidth: 400,
          wordBreak: "break-all",
          whiteSpace: "normal",
        }}
      >
        {value}
      </div>
    ) : (
      "-"
    ),
},
    {
      title: "完成时间",
      dataIndex: "finished_at",
      render: (value) => value || "-",
      },
    {
  title: "操作",
  render: (_, record) => {
    const mediaId = extractWechatMediaId(record.result_url);
    return mediaId ? (
      <Button size="small" type="link" onClick={() => handleViewWechatDraft(record)}>
        查看微信草稿
      </Button>
    ) : (
      "-"
    );
  },
      },
    {
  title: "失败原因",
  dataIndex: "error_msg",
  width: 360,
  render: (value) =>
    value ? (
      <div
        style={{
          maxWidth: 340,
          wordBreak: "break-all",
          whiteSpace: "normal",
        }}
      >
        {value}
      </div>
    ) : (
      "-"
    ),
},
  ];

  return (
    <div className="page">
      <div className="page-title">发布记录</div>

      <Card>
        <Table
  rowKey="id"
  loading={loading}
  columns={columns}
  dataSource={tasks}
  scroll={{ x: 1500 }}
  className="publish-table"
/>
          </Card>
          <Modal
  title="微信公众号草稿详情"
  open={draftModalOpen}
  onCancel={() => setDraftModalOpen(false)}
  footer={null}
  width={900}
  style={{ top: 40 }}
>
  {draftDetail?.news_item?.map((item, index) => (
    <Card key={index} style={{ marginBottom: 16 }}>
      <h2>{item.title}</h2>
      <p>
        <strong>作者：</strong>{item.author || "-"}
      </p>
      <p>
        <strong>摘要：</strong>{item.digest || "-"}
      </p>
      {item.thumb_url && (
        <p>
          <strong>封面：</strong>
          <a href={item.thumb_url} target="_blank" rel="noreferrer">
            打开封面
          </a>
        </p>
      )}
      {item.url && (
        <p>
          <strong>预览链接：</strong>
          <a href={item.url} target="_blank" rel="noreferrer">
            打开微信预览
          </a>
        </p>
      )}
     <div
  style={{
    marginTop: 16,
    padding: 16,
    background: "#f9fafb",
    borderRadius: 8,
    maxHeight: 420,
    overflow: "auto",
    wordBreak: "break-word",
    lineHeight: 1.8,
  }}
  dangerouslySetInnerHTML={{ __html: item.content }}
/>
    </Card>
  ))}
</Modal>
    </div>
  );
}

export default PublishTasks;