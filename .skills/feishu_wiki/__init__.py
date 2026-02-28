"""
feishu_wiki - 飞书知识库技能
提供飞书知识库的创建、管理、内容组织等功能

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
class FeishuWikiNode:
    """飞书知识库节点数据类"""
    node_id: str
    title: str
    content: str
    node_type: str  # "doc", "folder", "table"
    parent_id: str
    space_id: str
    created_at: str
    updated_at: str
    creator: str
    editor: str
    permission: str
    order: int = 0
    children_count: int = 0
    word_count: int = 0

@dataclass
class FeishuWikiSpace:
    """飞书知识库空间数据类"""
    space_id: str
    title: str
    description: str
    created_at: str
    updated_at: str
    creator: str
    editor: str
    permission: str
    node_count: int = 0
    member_count: int = 0

class FeishuWikiSkill:
    """飞书知识库技能"""
    
    def __init__(self, app_id: Optional[str] = None, app_secret: Optional[str] = None):
        """
        初始化飞书知识库技能
        
        Args:
            app_id: 飞书应用ID
            app_secret: 飞书应用密钥
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        
        # 设置路径
        self.config_dir = self.skill_dir / "config"
        self.cache_dir = self.skill_dir / "cache"
        self.export_dir = self.skill_dir / "exports"
        
        # 确保目录存在
        self.config_dir.mkdir(exist_ok=True)
        self.cache_dir.mkdir(exist_ok=True)
        self.export_dir.mkdir(exist_ok=True)
        
        # 加载配置
        self.config = self._load_config(app_id, app_secret)
        self.logger = self._setup_logger()
        
        # 初始化API客户端
        self.api_base = "https://open.feishu.cn/open-apis"
        self.access_token = None
        self.token_expires_at = 0
        
        # 初始化缓存
        self.space_cache = {}
        self.node_cache = {}
        self.cache_expiry = 300  # 5分钟缓存
        
        self.logger.info("飞书知识库技能初始化完成")
    
    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger('feishu_wiki')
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
                "default_permission": "team",
                "auto_cache": True,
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
            "default_permission": "team",
            "auto_cache": True,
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
                self.token_expires_at = time.time() + result["expire"] - 300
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
    
    def list_spaces(self, page_size: int = 20) -> List[FeishuWikiSpace]:
        """
        列出知识库空间
        
        Args:
            page_size: 每页大小
            
        Returns:
            List[FeishuWikiSpace]: 知识库空间列表
        """
        try:
            url = f"{self.api_base}/wiki/v2/spaces"
            params = {
                "page_size": page_size
            }
            
            response = self._make_api_request("GET", url, params=params)
            if not response or response.get("code") != 0:
                self.logger.error(f"获取知识库空间失败: {response}")
                return []
            
            spaces = []
            data = response.get("data", {})
            
            for space_data in data.get("spaces", []):
                space = FeishuWikiSpace(
                    space_id=space_data.get("space_id", ""),
                    title=space_data.get("title", ""),
                    description=space_data.get("description", ""),
                    created_at=space_data.get("created_at", ""),
                    updated_at=space_data.get("updated_at", ""),
                    creator=space_data.get("creator", {}).get("user_name", ""),
                    editor=space_data.get("editor", {}).get("user_name", ""),
                    permission=space_data.get("permission", ""),
                    node_count=space_data.get("node_count", 0),
                    member_count=space_data.get("member_count", 0)
                )
                spaces.append(space)
            
            return spaces
            
        except Exception as e:
            self.logger.error(f"获取知识库空间异常: {e}")
            return []
    
    def get_space(self, space_id: str) -> Optional[FeishuWikiSpace]:
        """
        获取知识库空间详情
        
        Args:
            space_id: 知识库空间ID
            
        Returns:
            FeishuWikiSpace: 知识库空间对象
        """
        cache_key = f"space_{space_id}"
        current_time = time.time()
        
        # 检查缓存
        if self.config.get("auto_cache", False) and cache_key in self.space_cache:
            cached_space, cached_time = self.space_cache[cache_key]
            if current_time - cached_time < self.cache_expiry:
                return cached_space
        
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}"
            
            response = self._make_api_request("GET", url)
            if not response or response.get("code") != 0:
                self.logger.error(f"获取知识库空间详情失败: {response}")
                return None
            
            data = response.get("data", {})
            
            space = FeishuWikiSpace(
                space_id=data.get("space_id", ""),
                title=data.get("title", ""),
                description=data.get("description", ""),
                created_at=data.get("created_at", ""),
                updated_at=data.get("updated_at", ""),
                creator=data.get("creator", {}).get("user_name", ""),
                editor=data.get("editor", {}).get("user_name", ""),
                permission=data.get("permission", ""),
                node_count=data.get("node_count", 0),
                member_count=data.get("member_count", 0)
            )
            
            # 更新缓存
            if self.config.get("auto_cache", False):
                self.space_cache[cache_key] = (space, current_time)
            
            return space
            
        except Exception as e:
            self.logger.error(f"获取知识库空间详情异常: {e}")
            return None
    
    def create_space(self, title: str, description: str = "", 
                    permission: str = None) -> Optional[FeishuWikiSpace]:
        """
        创建知识库空间
        
        Args:
            title: 空间标题
            description: 空间描述
            permission: 权限设置
            
        Returns:
            FeishuWikiSpace: 创建的知识库空间对象
        """
        if not permission:
            permission = self.config.get("default_permission", "team")
        
        try:
            url = f"{self.api_base}/wiki/v2/spaces"
            data = {
                "title": title,
                "description": description,
                "permission": permission
            }
            
            response = self._make_api_request("POST", url, data)
            if not response or response.get("code") != 0:
                self.logger.error(f"创建知识库空间失败: {response}")
                return None
            
            space_data = response.get("data", {}).get("space", {})
            space = FeishuWikiSpace(
                space_id=space_data.get("space_id", ""),
                title=space_data.get("title", ""),
                description=space_data.get("description", ""),
                created_at=space_data.get("created_at", ""),
                updated_at=space_data.get("updated_at", ""),
                creator=space_data.get("creator", {}).get("user_name", ""),
                editor=space_data.get("editor", {}).get("user_name", ""),
                permission=space_data.get("permission", ""),
                node_count=space_data.get("node_count", 0),
                member_count=space_data.get("member_count", 0)
            )
            
            self.logger.info(f"知识库空间创建成功: {title}")
            return space
            
        except Exception as e:
            self.logger.error(f"创建知识库空间异常: {e}")
            return None
    
    def list_nodes(self, space_id: str, parent_id: str = "root", 
                   page_size: int = 100) -> List[FeishuWikiNode]:
        """
        列出知识库节点
        
        Args:
            space_id: 知识库空间ID
            parent_id: 父节点ID (root表示根节点)
            page_size: 每页大小
            
        Returns:
            List[FeishuWikiNode]: 节点列表
        """
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes"
            params = {
                "parent_id": parent_id,
                "page_size": page_size
            }
            
            response = self._make_api_request("GET", url, params=params)
            if not response or response.get("code") != 0:
                self.logger.error(f"获取知识库节点失败: {response}")
                return []
            
            nodes = []
            data = response.get("data", {})
            
            for node_data in data.get("nodes", []):
                node = FeishuWikiNode(
                    node_id=node_data.get("node_id", ""),
                    title=node_data.get("title", ""),
                    node_type=node_data.get("obj_type", ""),
                    parent_id=node_data.get("parent_id", ""),
                    space_id=space_id,
                    created_at=node_data.get("created_at", ""),
                    updated_at=node_data.get("updated_at", ""),
                    creator=node_data.get("creator", {}).get("user_name", ""),
                    editor=node_data.get("editor", {}).get("user_name", ""),
                    permission=node_data.get("permission", ""),
                    order=node_data.get("order", 0),
                    children_count=node_data.get("children_count", 0),
                    word_count=node_data.get("word_count", 0)
                )
                nodes.append(node)
            
            return nodes
            
        except Exception as e:
            self.logger.error(f"获取知识库节点异常: {e}")
            return []
    
    def get_node(self, space_id: str, node_id: str) -> Optional[FeishuWikiNode]:
        """
        获取知识库节点详情
        
        Args:
            space_id: 知识库空间ID
            node_id: 节点ID
            
        Returns:
            FeishuWikiNode: 节点对象
        """
        cache_key = f"node_{space_id}_{node_id}"
        current_time = time.time()
        
        # 检查缓存
        if self.config.get("auto_cache", False) and cache_key in self.node_cache:
            cached_node, cached_time = self.node_cache[cache_key]
            if current_time - cached_time < self.cache_expiry:
                return cached_node
        
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes/{node_id}/content"
            
            response = self._make_api_request("GET", url)
            if not response or response.get("code") != 0:
                self.logger.error(f"获取知识库节点详情失败: {response}")
                return None
            
            data = response.get("data", {})
            
            # 获取节点基本信息
            node_info_url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes/{node_id}"
            node_info_response = self._make_api_request("GET", node_info_url)
            node_info = node_info_response.get("data", {}) if node_info_response else {}
            
            node = FeishuWikiNode(
                node_id=node_id,
                title=node_info.get("title", ""),
                content=data.get("content", ""),
                node_type=node_info.get("obj_type", ""),
                parent_id=node_info.get("parent_id", ""),
                space_id=space_id,
                created_at=node_info.get("created_at", ""),
                updated_at=node_info.get("updated_at", ""),
                creator=node_info.get("creator", {}).get("user_name", ""),
                editor=node_info.get("editor", {}).get("user_name", ""),
                permission=node_info.get("permission", ""),
                order=node_info.get("order", 0),
                children_count=node_info.get("children_count", 0),
                word_count=len(data.get("content", "").split()) if data.get("content") else 0
            )
            
            # 更新缓存
            if self.config.get("auto_cache", False):
                self.node_cache[cache_key] = (node, current_time)
            
            return node
            
        except Exception as e:
            self.logger.error(f"获取知识库节点详情异常: {e}")
            return None
    
    def create_node(self, space_id: str, parent_id: str, title: str, 
                   content: str = "", node_type: str = "doc") -> Optional[FeishuWikiNode]:
        """
        创建知识库节点
        
        Args:
            space_id: 知识库空间ID
            parent_id: 父节点ID
            title: 节点标题
            content: 节点内容
            node_type: 节点类型 (doc, folder, table)
            
        Returns:
            FeishuWikiNode: 创建的节点对象
        """
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes"
            data = {
                "parent_id": parent_id,
                "obj_type": node_type,
                "title": title,
                "content": content
            }
            
            response = self._make_api_request("POST", url, data)
            if not response or response.get("code") != 0:
                self.logger.error(f"创建知识库节点失败: {response}")
                return None
            
            node_data = response.get("data", {}).get("node", {})
            
            # 获取节点内容
            if content:
                content_url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes/{node_data.get('node_id')}/content"
                content_response = self._make_api_request("GET", content_url)
                if content_response and content_response.get("code") == 0:
                    content = content_response.get("data", {}).get("content", "")
            
            node = FeishuWikiNode(
                node_id=node_data.get("node_id", ""),
                title=title,
                content=content,
                node_type=node_type,
                parent_id=parent_id,
                space_id=space_id,
                created_at=node_data.get("created_at", ""),
                updated_at=node_data.get("updated_at", ""),
                creator=node_data.get("creator", {}).get("user_name", ""),
                editor=node_data.get("editor", {}).get("user_name", ""),
                permission=node_data.get("permission", ""),
                order=node_data.get("order", 0),
                children_count=0,
                word_count=len(content.split()) if content else 0
            )
            
            self.logger.info(f"知识库节点创建成功: {title}")
            return node
            
        except Exception as e:
            self.logger.error(f"创建知识库节点异常: {e}")
            return None
    
    def update_node_content(self, space_id: str, node_id: str, 
                           content: str) -> bool:
        """
        更新节点内容
        
        Args:
            space_id: 知识库空间ID
            node_id: 节点ID
            content: 新的内容
            
        Returns:
            bool: 是否更新成功
        """
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes/{node_id}/content"
            data = {
                "content": content
            }
            
            response = self._make_api_request("PUT", url, data)
            if not response or response.get("code") != 0:
                self.logger.error(f"更新节点内容失败: {response}")
                return False
            
            # 更新缓存
            cache_key = f"node_{space_id}_{node_id}"
            if self.config.get("auto_cache", False) and cache_key in self.node_cache:
                node, _ = self.node_cache[cache_key]
                node.content = content
                node.word_count = len(content.split())
                node.updated_at = datetime.now().isoformat()
                self.node_cache[cache_key] = (node, time.time())
            
            self.logger.info(f"节点内容更新成功: {node_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"更新节点内容异常: {e}")
            return False
    
    def delete_node(self, space_id: str, node_id: str) -> bool:
        """
        删除节点
        
        Args:
            space_id: 知识库空间ID
            node_id: 节点ID
            
        Returns:
            bool: 是否删除成功
        """
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes/{node_id}"
            
            response = self._make_api_request("DELETE", url)
            if not response or response.get("code") != 0:
                self.logger.error(f"删除节点失败: {response}")
                return False
            
            # 清除缓存
            cache_key = f"node_{space_id}_{node_id}"
            if self.config.get("auto_cache", False) and cache_key in self.node_cache:
                del self.node_cache[cache_key]
            
            self.logger.info(f"节点删除成功: {node_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"删除节点异常: {e}")
            return False
    
    def search_nodes(self, space_id: str, keyword: str, 
                    page_size: int = 50) -> List[FeishuWikiNode]:
        """
        搜索节点
        
        Args:
            space_id: 知识库空间ID
            keyword: 搜索关键词
            page_size: 每页大小
            
        Returns:
            List[FeishuWikiNode]: 匹配的节点列表
        """
        try:
            url = f"{self.api_base}/wiki/v2/spaces/{space_id}/nodes/search"
            params = {
                "query": keyword,
                "page_size": page_size
            }
            
            response = self._make_api_request("GET", url, params=params)
            if not response or response.get("code") != 0:
                self.logger.error(f"搜索节点失败: {response}")
                return []
            
            nodes = []
            data = response.get("data", {})
            
            for node_data in data.get("nodes", []):
                node = FeishuWikiNode(
                    node_id=node_data.get("node_id", ""),
                    title=node_data.get("title", ""),
                    node_type=node_data.get("obj_type", ""),
                    parent_id=node_data.get("parent_id", ""),
                    space_id=space_id,
                    created_at=node_data.get("created_at", ""),
                    updated_at=node_data.get("updated_at", ""),
                    creator=node_data.get("creator", {}).get("user_name", ""),
                    editor=node_data.get("editor", {}).get("user_name", ""),
                    permission=node_data.get("permission", ""),
                    order=node_data.get("order", 0),
                    children_count=node_data.get("children_count", 0),
                    word_count=node_data.get("word_count", 0)
                )
                nodes.append(node)
            
            return nodes
            
        except Exception as e:
            self.logger.error(f"搜索节点异常: {e}")
            return []
    
    def export_space(self, space_id: str, export_path: str, 
                    format: str = "markdown") -> bool:
        """
        导出知识库空间
        
        Args:
            space_id: 知识库空间ID
            export_path: 导出路径
            format: 导出格式
            
        Returns:
            bool: 是否导出成功
        """
        try:
            space = self.get_space(space_id)
            if not space:
                self.logger.error("获取知识库空间失败")
                return False
            
            # 创建目录结构
            space_dir = Path(export_path) / space.title
            space_dir.mkdir(parents=True, exist_ok=True)
            
            # 递归导出所有节点
            self._export_nodes_recursive(space_id, "root", space_dir, format)
            
            self.logger.info(f"知识库空间导出成功: {space.title} -> {export_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"导出知识库空间异常: {e}")
            return False
    
    def _export_nodes_recursive(self, space_id: str, parent_id: str, 
                               parent_dir: Path, format: str):
        """递归导出节点"""
        nodes = self.list_nodes(space_id, parent_id)
        
        for node in nodes:
            if node.node_type == "folder":
                # 创建文件夹
                folder_dir = parent_dir / node.title
                folder_dir.mkdir(exist_ok=True)
                self._export_nodes_recursive(space_id, node.node_id, folder_dir, format)
            else:
                # 导出文档
                content = self.get_node(space_id, node.node_id)
                if content and content.content:
                    if format == "markdown":
                        file_path = parent_dir / f"{node.title}.md"
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(f"# {node.title}\n\n")
                            f.write(content.content)
                    elif format == "html":
                        file_path = parent_dir / f"{node.title}.html"
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(f"<h1>{node.title}</h1>\n")
                            f.write(f"<div>{content.content}</div>")
    
    def get_node_tree(self, space_id: str, parent_id: str = "root") -> Dict[str, Any]:
        """
        获取节点树结构
        
        Args:
            space_id: 知识库空间ID
            parent_id: 父节点ID
            
        Returns:
            Dict[str, Any]: 树形结构
        """
        nodes = self.list_nodes(space_id, parent_id)
        
        tree = {
            "space_id": space_id,
            "parent_id": parent_id,
            "children": []
        }
        
        for node in nodes:
            node_info = {
                "node_id": node.node_id,
                "title": node.title,
                "node_type": node.node_type,
                "order": node.order,
                "children_count": node.children_count,
                "word_count": node.word_count
            }
            
            if node.node_type == "folder":
                # 递归获取子节点
                node_info["children"] = self.get_node_tree(space_id, node.node_id)["children"]
            
            tree["children"].append(node_info)
        
        return tree
    
    def clear_cache(self):
        """清除缓存"""
        self.space_cache.clear()
        self.node_cache.clear()
        self.logger.info("知识库缓存已清除")
    
    def get_skill_status(self) -> Dict[str, Any]:
        """获取技能状态"""
        try:
            # 测试连接
            spaces = self.list_spaces(page_size=1)
            
            return {
                "status": "connected" if spaces is not None else "disconnected",
                "cached_spaces": len(self.space_cache),
                "cached_nodes": len(self.node_cache),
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
    skill = FeishuWikiSkill()
    
    print("=== 飞书知识库技能测试 ===")
    
    # 测试技能状态
    status = skill.get_skill_status()
    print(f"技能状态: {status}")
    
    # 列出知识库空间
    if status.get("status") == "connected":
        print("\n列出知识库空间...")
        spaces = skill.list_spaces()
        
        if spaces:
            for space in spaces[:3]:  # 只显示前3个
                print(f"- {space.title} ({space.space_id})")
                print(f"  描述: {space.description}")
                print(f"  节点数: {space.node_count}")
                print()
                
                # 获取节点树
                print(f"  节点树结构:")
                tree = skill.get_node_tree(space.space_id)
                for child in tree["children"][:5]:  # 只显示前5个子节点
                    print(f"    - {child['title']} ({child['node_type']})")
                    print(f"      字数: {child.get('word_count', 0)}")
                    print(f"      子节点数: {child.get('children_count', 0)}")
                print()
        else:
            print("未找到知识库空间")
    else:
        print("技能未连接，需要配置app_id和app_secret")