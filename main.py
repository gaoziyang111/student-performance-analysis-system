from manager import StudentManager

manager = StudentManager()

print(f"已加载 {len(manager.students)} 条学生数据")

while True:
    print("\n====== 学生成绩管理系统 ======")
    print("1. 添加学生")
    print("2. 查询学生")
    print("3. 删除学生")
    print("4. 修改学生")
    print("5. 保存并退出")
    print("6. 计算平均分")
    print("7. 最高分")
    print("8. 最低分")
    print("9. 方差")
    print("10. 成绩排名")
    print("11. 成绩柱状图")
    print("12. 成绩分布图")
    print("13. Z-score分析")
    print("14. 异常值检测")
    print("15. 正态拟合")
    print("16. 成绩中位数")
    print("17. 四分位数")
    print("18. IQR分析")
    print("19. IQR异常检测")
    print("20. 箱线图")

    choice = input("请选择功能：")

    if choice == "1":
        sid = input("请输入学号：")

        if not sid.isdigit():
            print("学号必须是数字")
            continue

        name = input("请输入姓名：")
        
        try:
            score = float(input("请输入成绩:"))

            if score < 0 or score > 100:
                print("成绩必须在 0 ~ 100 之间")
                continue

        except ValueError:
            print("成绩必须是数字")
            continue

        if manager.add_student(sid, name, score):
            print("添加成功！")
        else:
            print("学号已存在")

    elif choice == "2":
        sid = input("请输入学号：")
        student = manager.find_student(sid)

        if student:
            print(student)
        else:
            print("未找到该学生")

    elif choice == "3":
        sid = input("请输入学号：")

        if manager.remove_student(sid):
            print("删除成功")
        else:
            print("学生不存在")

    elif choice == "4":
        sid = input("请输入要修改的学号:")

        new_name = input("请输入新姓名(直接回车跳过):")
        score_input = input("请输入新成绩(直接回车跳过):")

        new_score = None

        if score_input:
            try:
                new_score = float(score_input)

                if new_score < 0 or new_score > 100:
                    print("成绩必须在 0 ~ 100 之间")
                    continue

            except ValueError:
                print("成绩必须是数字")
                continue
        
        if manager.update_student(sid, new_name, new_score):
            print("修改成功")
        else:
            print("学生不存在")

    elif choice == "5":
        manager.save()
        print("数据已保存，系统退出")
        break

    elif choice == "6":
        ave = manager.calculate_average()
        print(f"平均分:{ave:.2f}")

    elif choice == "7":
        student = manager.get_highest_score_student()
        
        if student:
            print("最高分学生:")
            print(student)

    elif choice == "8":
        student = manager.get_lowest_score_student()
        
        if student:
            print("最低分学生:")
            print(student)

    elif choice == "9":
        var = manager.calculate_variance()
        print(f"方差: {var:.2f}")

    elif choice == "10":
        ranked = manager.rank_students()

        print("===== 成绩排名 =====")

        for i, student in enumerate(ranked, start = 1):
            print(f"{i}. {student}")

    elif choice == "11":
        manager.visualize_scores()

    elif choice == "12":
        manager.visualize_distribution()

    elif choice == "13":
        z_scores = manager.calculate_z_scores()

        for sid, z in z_scores.items():
            student = manager.find_student(sid)
            print(f"{student.name}: z = {z:.2f}")

    elif choice == "14":
        outliers = manager.detect_outliers()

        if outliers:
            print("异常学生: ")
            for student in outliers:
                print(student)
        else:
            print("无异常值")

    elif choice == "15":
        manager.visualize_normal_fit()

    elif choice == "16":
        print(f"成绩中位数:{manager.calculate_median()}")

    elif choice == "17":
        q = manager.calculate_quartiles()

        if q:
            q1, q2, q3 = q
            print(f"Q1 = {q1}")
            print(f"Q2 = {q2}")
            print(f"Q3 = {q3}")

    elif choice == "18":
        print(f"IQR: (manager.calculate_iqr():.2f)")

    elif choice == "19":
        print(outliers)

    elif choice == "20":
        manager.visualize_boxplot()

    else:
        print("输入无效，请重新选择")




