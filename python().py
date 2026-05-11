def seupal() :
    users = {}

    while True :
        print("\n--- [ 메인메뉴 ] ---")
        print("1. 회원가입")
        print("2. 로그인")
        print("3. 종료")

        most = input("원하는 번호를 입력하세요: ")

        if most == "1" :
            print("\n [회원가입] ")
            user_id = input("사용할 ID 입력: ")

            if user_id in users :
                print("이미 존재하는 ID 입니다." )
            else:
                login_pw = input("사용할 pw 입력: ")
                users[user_id] = login_pw
                print(f"회원가입 완료 {user_id}")

        elif most == "2" :
            print("\n[로그인]")
            login_id = input("ID: ")
            login_pw = input("PW: ")
                #login_id가 users딕셔너리에 이름표로 붙어있는지 확인 
            if login_id in users and users[login_id] == login_pw : #users딕셔너리에 login_id를 열었을때 나오는 값이 login_pw와 같으닞 확인
                print(f"\n 로그인 성공 {login_id}접속")
                #로그인 상태
                while True :
                    print("\n [로그인 상태] ")
                    print(" 1 [비밀번호 변결] ")
                    print(" 2 [로그아웃 -> 아무키나 입력] ")
                    logout_most = input("로그아웃 (Y) ")

                    sud = input("원하는 번호를 입력하새요: ")

                    if sud == "1" :
                        old_pw = input("현재 비밀번호를 입력: ")

                        if old_pw == users[login_id]:
                            u_pw = input("새로운 비밀번호를 입력하세요: ")
                            users[login_id] = u_pw
                            print("비밀번호가 업데이트 되었습니다.")
                        else:
                            print("현재 비밀번호가 일치하지 않습니다.")

                    elif sud == "2" :
                        print("로그아웃 되어 메인 되면으로 돌아갑니다.")
                        break
                    else:
                        print("잘못된 입력입니다.")
                                
                    print("메인화면으로")
                    break
            else:
                print("ID 또는 PW가 일치하지 않음")
            
        elif most == '3' :
            print("종료")
            break
        else:
            print('다시 돌아가기 1,2,3')

if __name__ == "__main__" :
    seupal()