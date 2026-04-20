import flask
app = flask.Flask(__name__)
@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if flask.request.method == 'POST' and 'username' in flask.request.form and 'password' in flask.request.form:
        username = flask.request.form['username']
        password = flask.request.form['password']
        if username == 'admin' and password == 'admin':
            msg = 'Logged in successfully!'
        else:
            msg = 'Incorrect username / password!'
    return flask.render_template('login.html', msg=msg)
@app.route('/logout')
def logout():
    return 'Logged out successfully!'
if __name__ == '__main__':    
    app.run(debug=True)
