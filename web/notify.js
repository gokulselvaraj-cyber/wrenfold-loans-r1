const path = require('path');

function sendNotice(channel, notice) {
  const sender = require(path.join(__dirname, 'channels', channel));
  return sender.send(notice);
}

module.exports = { sendNotice };
