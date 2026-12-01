---
layout: default
title: Home
---

## 自己紹介

simamisです。

技術と面白い物と甘い物が好きです。

最近になって、こういうものがあったら便利なんだろうなと思って、やっとこさこんな感じのページを作ることにしました。

**GitHub:** [sima05020](https://github.com/sima05020)

---

## 来歴

2023/04 --国立大学理工学部　入学

  | 2024/06~ 燈株式会社 インターン開始
<br>

---

## スキル

- Python
  - 一通りできる。データ処理系や機械学習系には特に慣れている。パッケージ管理はuvが至高。
- JavaScript
  - 勉強を初めてしばらくという感じ。基本的な操作は大体可能、必要なものを調べつつ実装できるというくらい。当然ながら最近webアプリ作るとき全部これ。React好き。
- C
  - 大学の授業で勉強した。これも大体できる。RTA用のタイマーとか作って遊んでました。最近触ってないけど。
- C++
  - 最近勉強中。ゲームを作るところまで行きたいんだけど、前途多難ではある。C#の方がいいかもしれない。
- Java
  - これも授業で修めた。ネット対戦するオセロ作るところまではできたが、あんまり好きではない。
- Git/GitHub
  - 日常で死闘する中で習得した。大体のやりたいことは自己解決できる程度に使える。
- LaTeX
  - 基本的に文書を全部これで書いているので自信はいくらかある
- 他、触ったことがあるものはいっぱい
  - (Ruby,Unity,Rust,C#,TypeScript,SQL,Ubuntsu,k8s,Docker,shell,conda,Matlab,Flask,GitHub codespace)
<br>

---

## コンテンツ一覧
作ったものを記事としてまとめておこうと思います。自分が主体となって書いたコードをまとめて、軽い説明を添える程度にしておく予定。

---

<br>

<div class="posts">
  {% for post in site.posts %}
    <article class="post">
      <h2><a href="{{ post.url }}">{{ post.title }}</a></h2>

      <div class="tags">
        {% for tag in post.tags %}
          <a href="/tags/{{ tag | slugify }}/" class="tag">{{ tag }}</a>
        {% endfor %}
      </div>

      <div class="entry">
        {{ post.excerpt }}
      </div>

      <a href="{{ post.url }}" class="read-more">続きを読む</a>
    </article>
  {% endfor %}
</div>