# 和色カメラ

カメラや写真に写った色を、日本の伝統色250色の中からいちばん近い色に言い当てるWebアプリです。

- 画面をタップした場所の色名・ローマ字・カラーコードを表示
- 写真と色名を1枚のカードにして保存・シェア
- 見つけた色は図鑑に集まり、全250色のコンプリートを目指せます

写真や映像はブラウザの中だけで処理され、どこにも送信されません。図鑑の記録もその端末のブラウザにだけ保存されます。

## 使い方

`index.html` 1ファイルで動きます。https で配信すると、ブラウザのカメラ許可を経てライブカメラが使えます。

## クレジット

- 色名とカラーコード: [NIPPON COLORS](https://nipponcolors.com/)（書籍『日本の伝統色 The Traditional Colors of Japan』PIE Books を元にした一覧）を、[wsuzume/jpcolor](https://github.com/wsuzume/jpcolor) のデータから使用
- 色の近さ: CIEDE2000 色差
- フォント: Shippori Mincho / Zen Kaku Gothic New（Google Fonts, SIL Open Font License）
