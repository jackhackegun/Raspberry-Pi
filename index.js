let n = 0;
const num = document.getElementById("addd");

function add() {
    // 원하는 주소로 이동
    location.href = 'http://10.150.3.108:5000/' + n;
    // 값 초기화
    n = 0;
    num.innerHTML = n;
}
)
