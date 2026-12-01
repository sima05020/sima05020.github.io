---
layout: post
title:  markdownで遊ぶマインスイーパーを生成する。
tags:   [markdown,遊び,パズル]
---

### 文脈
こういうツイートがあった
<div markdown="0"><blockquote class="twitter-tweet"><p lang="ja" dir="ltr">知り合いがdiscordに絵文字でマインスイーパ作ってて面白いじゃんと思ってやってみたら最悪だった <a href="https://t.co/FcstEI9ykL">pic.twitter.com/FcstEI9ykL</a></p>&mdash; さげ (@sage_2dx) <a href="https://twitter.com/sage_2dx/status/1857077594404827363?ref_src=twsrc%5Etfw">November 14, 2024</a></blockquote> <script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script></div>

ので、これを再現したくて、再現できるようなものを作った。そこそこバズって嬉しかったです。

### ざっくり紹介

[このURLからアクセスしてもらってみた方が早いと思う](https://github.com/sima05020/minesweeper_in_discord_generator)

:zero::one:||:bomb:||||:one:||:one:||:one:||
:zero::one:||:one:||||:one:||||:one:||||:bomb:||
:one::one:||:one:||||:one:||||:two:||||:two:||
:two:||:bomb:||||:two:||:two:||:bomb:||||:two:||
||:two:||||:bomb:||:two:||:three:||||:bomb:||||:three:||
:one::two:||:two:||:three:||:bomb:||||:two:||
:zero::one:||:bomb:||||:four:||||:three:||||:two:||
:zero::one:||:two:||||:bomb:||||:bomb:||||:one:||

...みたいな感じでマインスイーパーを生成できる。Discordで使うことを意図しているので、こういう構造になっている。
なんか、無限マインスイーパーとか作ってみたいような気もする。プチプチをつぶすみたいな感じで作れたらいいよね。

後述の通り、本来はDiscordのBotのためのロジックとして作成したのでPythonを使ってPyscriptで動かしていたのだけど、久々に見たらPyscriptが死んでいたので、全てめんどくさくなってJavascriptで全編書き直しました。