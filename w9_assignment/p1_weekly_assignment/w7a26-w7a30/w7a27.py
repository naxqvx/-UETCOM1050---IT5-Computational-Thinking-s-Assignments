def is_valid(brackets):
    dict={
        ')':'(',
        ']':'[',
        '}':'{'
    }
    st=[]
    for br in brackets:
        if br in '([{':
            st.append(br)
        else:
            if not st or st.pop()!=dict[br]:
                return False
    return not st
str=input()
print(is_valid(str))