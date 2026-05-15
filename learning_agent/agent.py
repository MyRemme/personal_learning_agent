import json
import os

class LearningPathAgent:
    def __init__(self):
        # 读取资源库
        resource_path = os.path.join(os.path.dirname(__file__), "resources.json")
        with open(resource_path, 'r', encoding='utf-8') as f:
            self.resources = json.load(f)

    def assess_user(self, user_info):
        self.user_info = user_info
        print(f"欢迎 {user_info['name']}！根据你的目标和时间，我为你规划学习路径。")

    def recommend_path(self):
        path = {}
        for goal in self.user_info['goals']:
            level_order = ['beginner', 'intermediate', 'advanced']
            current_index = level_order.index(self.user_info['current_level'].get(goal, 'beginner'))
            courses = [course for course in self.resources.get(goal, [])
                       if level_order.index(course['level']) >= current_index]
            path[goal] = courses
        self.learning_path = path
        return path

    def display_path(self):
        print("\n=== 个性化学习路径 ===")
        for goal, courses in self.learning_path.items():
            print(f"\n目标领域: {goal}")
            for i, course in enumerate(courses, start=1):
                print(f"{i}. {course['name']} ({course['level']}, {course['duration']}小时)")
        print("\n建议每周学习时间: {}小时".format(self.user_info['available_time_per_week']))