"""
feishu_doc - 飞书文档技能
提供飞书文档的创建、编辑、读取、删除等功能

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import requests
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional, Union
import logging
from dataclasses import dataclass

@dataclass
class FeishuDocument:
    """飞书文档数据类"""
    doc_id: str
    title: str
    content: str
    created_at: str
    updated_at: str
    creator: str
    editor: str
    permission: str
    word_count: int = 0
    version: int = 1

class FeishuDocSkill:
    """飞书文档技能"""
    
    def __init__(self, app_id: Optional[str] = None, app_secret: Optional[str] = None):
        """
        初始化飞书文档技能
        
        Args:
            app_id: 飞书应用ID
            app_secret: 飞书应用密钥
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置路径
        self.config_dir = self.skill_dir / "config"
        self.docs_dir = self.skill_dir / "docs"
        self.templates_dir = self.skill_dir / "templates"
        
        # 确保目录存在
        self.config_dir.mkdir(exist_ok=True)
        self.docs_dir.mkdir(exist_ok=True)
        self.templates_dir.mkdir(exist_ok=True)
        
        # 加载配置
        self.config = self._load_config(app_id, app_secret)
        self.logger = self._setup_logger()
        
        # 初始化API客户端
        self.api_base = "https://open.feishu.cn/open-apis"
        self.access_token = None
        self.token_expires_at = 0
        
        # 初始化文档缓存
        self.doc_cache = {}
        self.cache_expiry = 300  # 5分钟缓存
        
        self.logger.info("飞书文档技能初始化完成")
    
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('feishu_doc')
        logger.setLevel(logging.INFO)
        
        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # 创建格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(console_handler)
        
        return logger
    
    def _load_config(self, app_id: Optional[str], app_secret: Optional[str]) -> Dict[str, Any]:
        """加载配置文件"""
        config_path = self.config_dir / "config.json"
        
        # 如果提供了参数，使用提供的参数
        if app_id and app_secret:
            config = {
                "app_id": app_id,
                "app_secret": app_secret,
                "api_base": "https://open.feishu.cn/open-apis",
                "default_permission": "private",
                "auto_save": True,
                "max_retries": 3,
                "request_timeout": 30
            }
            
            # 保存配置
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            
            return config
        
        # 尝试从文件加载
        if config_path.exists():
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.error(f"加载配置文件失败: {e}")
        
        # 返回默认配置
        return {
            "app_id": None,
            "app_secret": None,
            "api_base": "https://open.feishu.cn/open-apis",
            "default_permission": "private",
            "auto_save": True,
            "max_retries": 3,
            "request_timeout": 30
        }
    
    def _get_access_token(self) -> bool:
        """获取访问令牌"""
        if self.access_token and time.time() < self.token_expires_at:
            return True
        
        if not self.config.get("app_id") or not self.config.get("app_secret"):
            self.logger.error("缺少app_id或app_secret配置")
            return False
        
        try:
            url = f"{self.api_base}/auth/v3/tenant_access_token/internal"
            data = {
                "app_id": self.config["app_id"],
                "app_secret": self.config["app_secret"]
            }
            
            response = requests.post(url, json=data, timeout=self.config["request_timeout"])
            response.raise_for_status()
            
            result = response.json()
            if result.get("code") == 0:
                self.access_token = result["tenant_access_token"]
                self.token_expires_at = time.time() + result["expire"] - 300  # 提前5分钟过期
                return True
            else:
                self.logger.error(f"获取访问令牌失败: {result}")
                return False
                
        except Exception as e:
            self.logger.error(f"获取访问令牌异常: {e}")
            return False
    
    def _make_api_request(self, method: str, endpoint: str, data: Optional[Dict] = None, 
                         params: Optional[Dict] = None) -> Optional[Dict]:
        """发送API请求"""
        if not self._get_access_token():
            return None
        
        url = f"{self.api_base}{endpoint}"
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, params=params, 
                                      timeout=self.config["request_timeout"])
            elif method.upper() == "POST":
                response = requests.post(url, headers=headers, json=data,
                                       timeout=self.config["request_timeout"])
            elif method.upper() == "PUT":
                response = requests.put(url, headers=headers, json=data,
                                      timeout=self.config["request_timeout"])
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=headers, json=data,
                                         timeout=self.config["request_timeout"])
            else:
                self.logger.error(f"不支持的HTTP方法: {method}")
                return None
            
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            self.logger.error(f"API请求失败: {e}")
            return None
    
    def create_document(self, title: str, content: str = "", 
                       permission: str = None) -> Optional[FeishuDocument]:
        """
        创建飞书文档
        
        Args:
            title: 文档标题
            content: 文档内容
            permission: 权限设置 (private, team, public)
            
        Returns:
            FeishuDocument: 创建的文档对象
        """
        if not permission:
            permission = self.config.get("default_permission", "private")
        
        try:
            # 创建文档
            url = f"{self.api_base}/docx/v1/documents/create"
            data = {
                "title": title,
                "permission": permission
            }
            
            response = self._make_api_request("POST", url, data)
            if not response or response.get("code") != 0:
                self.logger.error(f"创建文档失败: {response}")
                return None
            
            doc_id = response.get("data", {}).get("document", {}).get("doc_id")
            if not doc_id:
                self.logger.error("获取文档ID失败")
                return None
            
            # 写入内容
            if content:
                if not self.update_document_content(doc_id, content):
                    self.logger.error("写入文档内容失败")
                    return None
            
            # 获取文档信息
            document = self.get_document(doc_id)
            if document:
                self.logger.info(f"文档创建成功: {title} ({doc_id})")
            
            return document
            
        except Exception as e:
            self.logger.error(f"创建文档异常: {e}")
            return None
    
    def get_document(self, doc_id: str, force_refresh: bool = False) -> Optional[FeishuDocument]:
        """
        获取文档信息
        
        Args:
            doc_id: 文档ID
            force_refresh: 是否强制刷新缓存
            
        Returns:
            FeishuDocument: 文档对象
        """
        cache_key = doc_id
        current_time = time.time()
        
        # 检查缓存
        if not force_refresh and cache_key in self.doc_cache:
            cached_doc, cached_time = self.doc_cache[cache_key]
            if current_time - cached_time < self.cache_expiry:
                return cached_doc
        
        try:
            url = f"{self.api_base}/docx/v1/documents/{doc_id}"
            
            response = self._make_api_request("GET", url)
            if not response or response.get("code") != 0:
                self.logger.error(f"获取文档失败: {response}")
                return None
            
            data = response.get("data", {}).get("document", {})
            
            # 解析文档内容
            content_url = f"{self.api_base}/docx/v1/documents/{doc_id}/content"
            content_response = self._make_api_request("GET", content_url)
            content = ""
            
            if content_response and content_response.get("code") == 0:
                content = content_response.get("data", {}).get("content", "")
            
            # 创建文档对象
            document = FeishuDocument(
                doc_id=data.get("doc_id", ""),
                title=data.get("title", ""),
                content=content,
                created_at=data.get("created_at", ""),
                updated_at=data.get("updated_at", ""),
                creator=data.get("creator", {}).get("user_name", ""),
                editor=data.get("editor", {}).get("user_name", ""),
                permission=data.get("permission", ""),
                word_count=len(content.split()) if content else 0,
                version=data.get("version", 1)
            )
            
            # 更新缓存
            self.doc_cache[cache_key] = (document, current_time)
            
            return document
            
        except Exception as e:
            self.logger.error(f"获取文档异常: {e}")
            return None
    
    def update_document_content(self, doc_id: str, content: str) -> bool:
        """
        更新文档内容
        
        Args:
            doc_id: 文档ID
            content: 新的文档内容
            
        Returns:
            bool: 是否更新成功
        """
        try:
            # 飞书文档内容更新需要使用特定的格式
            # 这里简化处理，直接通过API更新
            url = f"{self.api_base}/docx/v1/documents/{doc_id}/content"
            data = {
                "content": content
            }
            
            response = self._make_api_request("PUT", url, data)
            if not response or response.get("code") != 0:
                self.logger.error(f"更新文档内容失败: {response}")
                return False
            
            # 更新缓存
            if doc_id in self.doc_cache:
                doc, _ = self.doc_cache[doc_id]
                doc.content = content
                doc.word_count = len(content.split())
                doc.updated_at = datetime.now().isoformat()
                doc.version += 1
                self.doc_cache[doc_id] = (doc, time.time())
            
            self.logger.info(f"文档内容更新成功: {doc_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"更新文档内容异常: {e}")
            return False
    
    def delete_document(self, doc_id: str) -> bool:
        """
        删除文档
        
        Args:
            doc_id: 文档ID
            
        Returns:
            bool: 是否删除成功
        """
        try:
            url = f"{self.api_base}/docx/v1/documents/{doc_id}"
            
            response = self._make_api_request("DELETE", url)
            if not response or response.get("code") != 0:
                self.logger.error(f"删除文档失败: {response}")
                return False
            
            # 清除缓存
            if doc_id in self.doc_cache:
                del self.doc_cache[doc_id]
            
            self.logger.info(f"文档删除成功: {doc_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"删除文档异常: {e}")
            return False
    
    def list_documents(self, page_size: int = 20, page_token: str = "") -> List[FeishuDocument]:
        """
        列出文档
        
        Args:
            page_size: 每页大小
            page_token: 页面令牌
            
        Returns:
            List[FeishuDocument]: 文档列表
        """
        try:
            url = f"{self.api_base}/docx/v1/documents"
            params = {
                "page_size": page_size,
                "page_token": page_token
            }
            
            response = self._make_api_request("GET", url, params=params)
            if not response or response.get("code") != 0:
                self.logger.error(f"获取文档列表失败: {response}")
                return []
            
            documents = []
            data = response.get("data", {})
            
            for doc_data in data.get("documents", []):
                # 创建文档对象
                document = FeishuDocument(
                    doc_id=doc_data.get("doc_id", ""),
                    title=doc_data.get("title", ""),
                    content="",
                    created_at=doc_data.get("created_at", ""),
                    updated_at=doc_data.get("updated_at", ""),
                    creator=doc_data.get("creator", {}).get("user_name", ""),
                    editor=doc_data.get("editor", {}).get("user_name", ""),
                    permission=doc_data.get("permission", ""),
                    version=doc_data.get("version", 1)
                )
                documents.append(document)
            
            return documents
            
        except Exception as e:
            self.logger.error(f"获取文档列表异常: {e}")
            return []
    
    def search_documents(self, keyword: str, page_size: int = 20) -> List[FeishuDocument]:
        """
        搜索文档
        
        Args:
            keyword: 搜索关键词
            page_size: 每页大小
            
        Returns:
            List[FeishuDocument]: 匹配的文档列表
        """
        try:
            url = f"{self.api_base}/docx/v1/documents/search"
            params = {
                "query": keyword,
                "page_size": page_size
            }
            
            response = self._make_api_request("GET", url, params=params)
            if not response or response.get("code") != 0:
                self.logger.error(f"搜索文档失败: {response}")
                return []
            
            documents = []
            data = response.get("data", {})
            
            for doc_data in data.get("documents", []):
                # 创建文档对象
                document = FeishuDocument(
                    doc_id=doc_data.get("doc_id", ""),
                    title=doc_data.get("title", ""),
                    content="",
                    created_at=doc_data.get("created_at", ""),
                    updated_at=doc_data.get("updated_at", ""),
                    creator=doc_data.get("creator", {}).get("user_name", ""),
                    editor=doc_data.get("editor", {}).get("user_name", ""),
                    permission=doc_data.get("permission", ""),
                    version=doc_data.get("version", 1)
                )
                documents.append(document)
            
            return documents
            
        except Exception as e:
            self.logger.error(f"搜索文档异常: {e}")
            return []
    
    def export_document(self, doc_id: str, format: str = "markdown") -> Optional[str]:
        """
        导出文档
        
        Args:
            doc_id: 文档ID
            format: 导出格式 (markdown, html, plain_text)
            
        Returns:
            str: 导出的文档内容
        """
        try:
            url = f"{self.api_base}/docx/v1/documents/{doc_id}/export"
            params = {
                "type": format
            }
            
            response = self._make_api_request("GET", url, params=params)
            if not response or response.get("code") != 0:
                self.logger.error(f"导出文档失败: {response}")
                return None
            
            content = response.get("data", {}).get("content", "")
            self.logger.info(f"文档导出成功: {doc_id} ({format})")
            return content
            
        except Exception as e:
            self.logger.error(f"导出文档异常: {e}")
            return None
    
    def import_document(self, title: str, file_path: str, 
                       permission: str = None) -> Optional[FeishuDocument]:
        """
        导入文档
        
        Args:
            title: 文档标题
            file_path: 文件路径
            permission: 权限设置
            
        Returns:
            FeishuDocument: 导入的文档对象
        """
        try:
            # 读取文件内容
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 创建文档
            return self.create_document(title, content, permission)
            
        except Exception as e:
            self.logger.error(f"导入文档异常: {e}")
            return None
    
    def get_document_statistics(self, doc_id: str) -> Dict[str, Any]:
        """
        获取文档统计信息
        
        Args:
            doc_id: 文档ID
            
        Returns:
            Dict[str, Any]: 统计信息
        """
        try:
            document = self.get_document(doc_id)
            if not document:
                return {}
            
            return {
                "doc_id": document.doc_id,
                "title": document.title,
                "word_count": document.word_count,
                "character_count": len(document.content),
                "version": document.version,
                "created_at": document.created_at,
                "updated_at": document.updated_at,
                "creator": document.creator,
                "editor": document.editor,
                "permission": document.permission
            }
            
        except Exception as e:
            self.logger.error(f"获取文档统计信息异常: {e}")
            return {}
    
    def backup_document(self, doc_id: str, backup_path: str) -> bool:
        """
        备份文档
        
        Args:
            doc_id: 文档ID
            backup_path: 备份路径
            
        Returns:
            bool: 是否备份成功
        """
        try:
            document = self.get_document(doc_id)
            if not document:
                return False
            
            # 创建备份内容
            backup_content = f"""# 文档备份

## 基本信息
- 文档ID: {document.doc_id}
- 标题: {document.title}
- 创建时间: {document.created_at}
- 更新时间: {document.updated_at}
- 创建者: {document.creator}
- 编辑者: {document.editor}
- 权限: {document.permission}
- 字数: {document.word_count}
- 版本: {document.version}

## 文档内容
{document.content}
"""
            
            # 写入备份文件
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(backup_content)
            
            self.logger.info(f"文档备份成功: {doc_id} -> {backup_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"备份文档异常: {e}")
            return False
    
    def clear_cache(self):
        """清除缓存"""
        self.doc_cache.clear()
        self.logger.info("文档缓存已清除")
    
    def get_skill_status(self) -> Dict[str, Any]:
        """获取技能状态"""
        try:
            # 测试连接
            test_doc = self.list_documents(page_size=1)
            
            return {
                "status": "connected" if test_doc is not None else "disconnected",
                "cached_documents": len(self.doc_cache),
                "api_base": self.api_base,
                "config_loaded": bool(self.config),
                "token_valid": bool(self.access_token and time.time() < self.token_expires_at)
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }

# 使用示例
if __name__ == "__main__":
    skill = FeishuDocSkill()
    
    print("=== 飞书文档技能测试 ===")
    
    # 测试技能状态
    status = skill.get_skill_status()
    print(f"技能状态: {status}")
    
    # 创建测试文档
    if status.get("status") == "connected":
        print("\n创建测试文档...")
        doc = skill.create_document("测试文档", "这是一个测试文档的内容。")
        
        if doc:
            print(f"文档创建成功: {doc.title}")
            
            # 获取文档信息
            print(f"文档ID: {doc.doc_id}")
            print(f"字数: {doc.word_count}")
            
            # 更新文档
            print("\n更新文档内容...")
            success = skill.update_document_content(doc.doc_id, "更新后的文档内容，包含更多文本。")
            
            if success:
                print("文档更新成功")
                
                # 获取统计信息
                stats = skill.get_document_statistics(doc.doc_id)
                print(f"统计信息: {stats}")
                
                # 列出文档
                print("\n列出所有文档:")
                docs = skill.list_documents()
                for d in docs[:5]:  # 只显示前5个
                    print(f"- {d.title} ({d.doc_id})")
                
                # 清理
                print("\n删除测试文档...")
                skill.delete_document(doc.doc_id)
                print("测试文档已删除")
    else:
        print("技能未连接，需要配置app_id和app_secret")