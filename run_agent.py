from learning_agent.agent import LearningPathAgent

def main():
    # 示例用户信息
    user_info = {
        'name': 'Alice',
        'goals': ['Python', 'Data Science'],
        'current_level': {'Python': 'beginner', 'Data Science': 'beginner'},
        'available_time_per_week': 10
    }

    agent = LearningPathAgent()
    agent.assess_user(user_info)
    agent.recommend_path()
    agent.display_path()

if __name__ == "__main__":
    main()