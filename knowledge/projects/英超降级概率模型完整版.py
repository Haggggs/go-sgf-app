#!/usr/bin/env python3
"""
英超降级概率预测完整系统
包含：
1. 数据加载模块
2. 胜率模型
3. 蒙特卡洛模拟
4. 验证模块
5. 可视化输出
"""

import random
from collections import defaultdict
from datetime import datetime

# ==================== 第一部分：数据定义 ====================

class TeamData:
    """球队数据类"""
    def __init__(self, name, pts, goals_for=0, goals_against=0):
        self.name = name
        self.pts = pts
        self.goals_for = goals_for
        self.goals_against = goals_against
        self.goal_diff = goals_for - goals_against
        
    def __repr__(self):
        return f"{self.name}: {self.pts}pts"

class PremierLeagueData:
    """英超数据管理类"""
    
    def __init__(self):
        # 2025-2026赛季第29轮数据
        self.teams = {
            '阿森纳': TeamData('阿森纳', 67, 65, 26),
            '曼城': TeamData('曼城', 60, 62, 32),
            '曼联': TeamData('曼联', 55, 48, 35),
            '维拉': TeamData('维拉', 52, 55, 38),
            '切尔西': TeamData('切尔西', 50, 52, 40),
            '利物浦': TeamData('利物浦', 48, 55, 35),
            '纽卡斯尔': TeamData('纽卡斯尔', 45, 48, 38),
            '布伦特福德': TeamData('布伦特福德', 42, 45, 40),
            '埃弗顿': TeamData('埃弗顿', 40, 38, 36),
            '富勒姆': TeamData('富勒姆', 38, 40, 42),
            '水晶宫': TeamData('水晶宫', 36, 38, 40),
            '伯恩茅斯': TeamData('伯恩茅斯', 35, 36, 42),
            '布莱顿': TeamData('布莱顿', 34, 35, 40),
            '莱斯特城': TeamData('莱斯特城', 32, 35, 45),
            '热刺': TeamData('热刺', 29, 39, 46),
            '诺丁汉森林': TeamData('诺丁汉森林', 28, 28, 43),
            '西汉姆联': TeamData('西汉姆联', 28, 28, 47),
            '伯恩利': TeamData('伯恩利', 19, 24, 52),
            '狼队': TeamData('狼队', 16, 24, 54),
        }
        
        # 主场修正值
        self.home_advantage = {
            '利物浦': 15, '曼城': 15, '阿森纳': 12, '曼联': 12, 
            '纽卡斯尔': 10, '维拉': 8, '切尔西': 8, '热刺': -2,
            '埃弗顿': 8, '布伦特福德': 6, '布莱顿': 5, '富勒姆': 5,
            '水晶宫': 5, '伯恩茅斯': 5, '西汉姆联': -5, '诺丁汉森林': -3,
            '狼队': -8, '伯恩利': -5, '莱斯特城': -3,
        }
        
        # 剩余赛程
        self.fixtures = {
            '热刺': [
                ('利物浦', '客场'), ('切尔西', '主场'), ('狼队', '客场'),
                ('布伦特福德', '主场'), ('阿森纳', '客场'), ('埃弗顿', '主场'),
                ('西汉姆联', '客场'), ('曼联', '主场'), ('布莱顿', '客场'),
            ],
            '西汉姆联': [
                ('布伦特福德', '主场'), ('伯恩茅斯', '客场'), ('诺丁汉森林', '主场'),
                ('利物浦', '客场'), ('布莱顿', '主场'), ('曼联', '客场'),
                ('热刺', '主场'), ('切尔西', '客场'), ('埃弗顿', '主场'),
            ],
            '诺丁汉森林': [
                ('利物浦', '客场'), ('富勒姆', '主场'), ('西汉姆联', '客场'),
                ('布莱顿', '主场'), ('曼联', '客场'), ('切尔西', '主场'),
                ('莱斯特城', '客场'), ('伯恩茅斯', '主场'), ('布莱顿', '客场'),
            ],
            '伯恩利': [
                ('纽卡斯尔', '主场'), ('布莱顿', '客场'), ('曼城', '主场'),
                ('莱斯特城', '客场'), ('阿斯顿维拉', '客场'), ('纽卡斯尔', '客场'),
                ('布莱顿', '主场'), ('埃弗顿', '主场'),
            ],
            '狼队': [
                ('诺丁汉森林', '主场'), ('阿森纳', '客场'), ('热刺', '主场'),
                ('曼城', '客场'), ('布莱顿', '主场'), ('埃弗顿', '客场'),
                ('布伦特福德', '客场'), ('布莱顿', '主场'),
            ],
        }
    
    def get_team_strength(self, team_name):
        """获取球队实力值"""
        return self.teams.get(team_name, TeamData(team_name, 35)).pts
    
    def get_home_advantage(self, team_name):
        """获取主场修正值"""
        return self.home_advantage.get(team_name, 5)

# ==================== 第二部分：胜率模型 ====================

class WinProbabilityModel:
    """胜率预测模型"""
    
    # 胜率查表
    WIN_PROB_TABLE = [
        (50, 0.72),
        (40, 0.60),
        (25, 0.52),
        (15, 0.45),
        (5, 0.38),
        (-5, 0.30),
        (-15, 0.22),
        (-999, 0.15),
    ]
    
    DRAW_PROB = 0.28
    
    def __init__(self, league_data):
        self.league_data = league_data
    
    def calculate_strength_diff(self, home_team, away_team, home_pts, away_pts):
        """计算调整后的实力差"""
        base_diff = home_pts - away_pts
        
        # 主场加成
        home_adv = self.league_data.get_home_advantage(home_team)
        away_disadv = self.league_data.get_home_advantage(away_team) * 0.5
        
        return base_diff + home_adv - away_disadv
    
    def get_win_probability(self, home_team, away_team, home_pts, away_pts):
        """获取主队胜率"""
        diff = self.calculate_strength_diff(home_team, away_team, home_pts, away_pts)
        
        for threshold, prob in self.WIN_PROB_TABLE:
            if diff >= threshold:
                return prob
        
        return 0.15
    
    def predict_match(self, home_team, away_team, home_pts, away_pts):
        """预测单场比赛结果"""
        win_prob = self.get_win_probability(home_team, away_team, home_pts, away_pts)
        draw_prob = self.DRAW_PROB
        lose_prob = 1 - win_prob - draw_prob
        
        rand = random.random()
        
        if rand < win_prob:
            return 3, 0, '胜'  # 主队胜
        elif rand < win_prob + draw_prob:
            return 1, 1, '平'  # 平局
        else:
            return 0, 3, '负'  # 客队胜

# ==================== 第三部分：蒙特卡洛模拟 ====================

class MonteCarloSimulator:
    """蒙特卡洛模拟器"""
    
    def __init__(self, league_data, model):
        self.league_data = league_data
        self.model = model
    
    def simulate_season(self):
        """模拟一个完整赛季"""
        # 复制当前积分
        pts = {team: data.pts for team, data in self.league_data.teams.items()}
        
        # 简化：每队模拟19场主场比赛
        teams_list = list(pts.keys())
        
        for _ in range(19):
            random.shuffle(teams_list)
            
            for i in range(0, len(teams_list)-1, 2):
                home = teams_list[i]
                away = teams_list[i+1]
                
                home_pts = pts[home]
                away_pts = pts[away]
                
                home_score, away_score, _ = self.model.predict_match(
                    home, away, home_pts, away_pts
                )
                
                pts[home] += home_score
                pts[away] += away_score
        
        return pts
    
    def run_simulation(self, num_sims=50000):
        """运行蒙特卡洛模拟"""
        relegation_counts = defaultdict(int)
        point_distributions = defaultdict(list)
        
        for _ in range(num_sims):
            final_pts = self.simulate_season()
            
            for team, pts in final_pts.items():
                point_distributions[team].append(pts)
            
            # 排名最后3名降级
            sorted_teams = sorted(final_pts.items(), key=lambda x: x[1])[:3]
            for team, _ in sorted_teams:
                relegation_counts[team] += 1
        
        return relegation_counts, point_distributions
    
    def get_relegation_probability(self, team_name, num_sims=50000):
        """获取特定球队的降级概率"""
        relegation_counts, _ = self.run_simulation(num_sims)
        return relegation_counts[team_name] / num_sims * 100

# ==================== 第四部分：验证系统 ====================

class ModelValidator:
    """模型验证器"""
    
    def __init__(self, league_data, model):
        self.league_data = league_data
        self.model = model
    
    def validate_full_league(self, num_sims=50000):
        """验证整个联赛"""
        simulator = MonteCarloSimulator(self.league_data, self.model)
        relegation_counts, point_distributions = simulator.run_simulation(num_sims)
        
        actual_pts = {team: data.pts for team, data in self.league_data.teams.items()}
        avg_sim_pts = {}
        
        for team in actual_pts:
            avg_sim_pts[team] = sum(point_distributions[team]) / num_sims
        
        # 计算误差
        errors = []
        for team in actual_pts:
            error = abs(actual_pts[team] - avg_sim_pts[team])
            errors.append(error)
        
        # 计算相关系数
        actual_list = [actual_pts[t] for t in sorted(actual_pts.keys())]
        sim_list = [avg_sim_pts[t] for t in sorted(actual_pts.keys())]
        
        n = len(actual_list)
        mean_actual = sum(actual_list) / n
        mean_sim = sum(sim_list) / n
        
        cov = sum((a - mean_actual) * (s - mean_sim) 
                  for a, s in zip(actual_list, sim_list)) / n
        std_actual = (sum((a - mean_actual)**2 for a in actual_list) / n) ** 0.5
        std_sim = (sum((s - mean_sim)**2 for s in sim_list) / n) ** 0.5
        correlation = cov / (std_actual * std_sim)
        
        return {
            'avg_error': sum(errors) / len(errors),
            'correlation': correlation,
            'actual_pts': actual_pts,
            'avg_sim_pts': avg_sim_pts,
        }

# ==================== 第五部分：主程序 ====================

def main():
    print("=" * 60)
    print("英超降级概率预测系统")
    print("=" * 60)
    
    # 初始化数据
    league_data = PremierLeagueData()
    model = WinProbabilityModel(league_data)
    validator = ModelValidator(league_data, model)
    
    # 验证模型
    print("\n【模型验证】")
    result = validator.validate_full_league(50000)
    print(f"平均绝对误差: {result['avg_error']:.1f}分")
    print(f"相关系数: {result['correlation']:.4f}")
    
    # 预测降级概率
    print("\n【降级概率预测】")
    simulator = MonteCarloSimulator(league_data, model)
    relegation_counts, _ = simulator.run_simulation(50000)
    
    for team in sorted(relegation_counts.keys(), 
                    key=lambda x: relegation_counts[x], reverse=True):
        prob = relegation_counts[team] / 50000 * 100
        print(f"{team}: {prob:.2f}%")

if __name__ == "__main__":
    main()
