function check() {
  var password = document.getElementById('pass').value;
  var confirm = document.getElementById('con').value;
  var message = document.getElementById('mess');
  var btn = document.getElementById('sub');
  
  if (password === confirm && password.length >= 8) {
    message.innerHTML = '';
    btn.disabled = false;
  } 
  else if (password.length < 8) {
    message.style.color = 'red';
    message.innerHTML = 'password less than 8 char';
    btn.disabled = true;
  }

  else if (password != confirm ){
    message.style.color = 'red';
    message.innerHTML = 'password not match';
    btn.disabled = true;
  }

  else {
    message.style.color = 'red';
    message.innerHTML = 'password error';
    btn.disabled = true;
  }
}

function toggleMenu() {
    const menu = document.getElementById("nav-menu");
    menu.classList.toggle("show");
}