# 02. 文法仕様（Grammar: English-Aligned + Frame/Modality）

Yoshogu の文法は、**日韓（SOV・漢語圏）の思考枠組みから英語的認知への架橋**を担うため、語順と統語構造を英語に準拠させつつ、作者の思考特性である **B（背景・前提の先置き）** と **C（断定しない余白）** を正規構文として組み込んでいます。

---

## 1. 基本文型と Bフレーム（背景→結論）

```text
[前提フレーム (B)],   [主語 (S)]  [時制/法助動詞 (C)/相]  [動詞 (V)]  [目的語 (O)]  [前置詞句 / 関係節]
```

- **B（前提・条件・空間フレーム）**: 議論の舞台となる空間・条件・理由は、カンマ（`,`）の前に置きます。
  - 例: `Nai a, yoshogu ze zai son.`（私の中で、与称具は存在し続けている。）
  - 例: `Yak chi ka son, a jan u ki.`（もしこれが存在しうるなら、私はそれを持つだろう。）
- **主節（英語準拠 SVO）**: カンマの後は英語と同じ厳密な **SVO** と**右分岐の後置修飾**で展開します。

---

## 2. 英語的認知への橋渡し（冠詞・数・時制）

すべての語根は無変化（完全無標）であり、英語で必須となる名詞の輪郭と時制は、直前に置く**1音節の漢字由来機能語**で明示します。

### ① 冠詞と数（名詞の輪郭）
実際の英語と同じく、**「純粋な抽象概念・総称」は無冠詞**とし、**個別の構造・有界な集合**には冠詞・数マーカーを必須とします。

| 英語の区別 | Yoshogu | パターン |
| :--- | :--- | :--- |
| 抽象・不可算（*symmetry, logic*） | *（無冠詞）* | `[N]` |
| 不定単数（*a ...*） | **`il`** + N | `il [N]` |
| 定単数（*the ...*） | **`sa`** + N | `sa [N]` |
| 不定複数（*...s*） | **`je`** + N | `je [N]` |
| 定複数（*the ...s*） | **`sa je`** + N | `sa je [N]` |

### ② 指示詞・代名詞・関係詞
- **指示詞**: `chi`（此: this）、`pi`（彼: that）
- **代名詞**: `a`（我: I）、`jo`（汝: you）、`ki`（其: it）
- **関係代名詞**: `so`（所: which / that） — 名詞の後ろに置いて右分岐修飾を作ります。
  - 例: `Pi so jung son gyon ze chi.`（かつて存在したそれは、これである傾向がある。）
- **疑問詞**: `ha`（何: what / which）

---

## 3. 時制・アスペクト・受動の助動詞連鎖

英語の助動詞システム（*Tense / Modal → have + -en → be + -ing → be + -en → Verb*）と **1対1で対応** します。

### 基本パーツ
- **現在・普遍時制**: *（無標）*（例：`A u ki.` = *I have it.*）
- **過去時制（`did`）**: **`jung`**（曾）
- **未来時制（`will`）**: **`jan`**（将）
- **コピュラ（`be`）**: **`ze`**（是）
- **所有・完了助動詞（`have`）**: **`u`**（有）
- **進行標識（`-ing`）**: **`zai`**（在）
- **完了分詞標識（`-en`）**: **`wan`**（完）
- **受動分詞標識（`-en`）**: **`su`**（受） / 動作主（`by`）は **`yu`**（由）
- **否定（`not`）**: **`bi`**（非） — 時制・助動詞の直後、または `ze` の直後に置く（英語の *do not* に相当する単純否定は `bi [V]` で表す）。

### 英語との対応パターン一覧
| 英語の時制・相・態 | Yoshogu 構造 | パターン例 |
| :--- | :--- | :--- |
| Simple Present | `S [V] O` | `A [V] ki.` |
| Simple Past | `S jung [V] O` | `A jung [V] ki.` |
| Future | `S jan [V] O` | `A jan [V] ki.` |
| Present Progressive | `S ze zai [V] O` | `A ze zai [V] ki.` |
| Past Progressive | `S jung ze zai [V] O` | `A jung ze zai [V] ki.` |
| Present Perfect | `S u wan [V] O` | `A u wan [V] ki.` |
| Present Perfect Progressive | `S u wan ze zai [V] O` | `A u wan ze zai [V] ki.` |
| Present Passive | `S ze su [V] (yu Agent)` | `Ki ze su [V] yu a.` |
| Past Passive | `S jung ze su [V] (yu Agent)` | `Ki jung ze su [V] yu a.` |
| Modal + Perfect | `S [Modal] u wan [V] O` | `A ka u wan [V] ki.` |

---

## 4. C（非断定・余白モダリティ）の体系

英語の法助動詞スロット（主語と動詞／`ze`・`u` の間）に配置し、断定を避けつつ論理的な確度と余白を表現します。

| マーカー | 漢字 | 意味・英語との対比 | ニュアンス |
| :--- | :--- | :--- | :--- |
| **`pil`** | 必 | *must* | 論理構造上そうならざるを得ない必然 |
| **`dan`** | 当 | *should / ought to* | 体系の整合性からの妥当・要請 |
| **`nung`** | 能 | *can* | 構造上の能力・成立可能性 |
| **`ka`** | 可 | *may* | 許容される可能性・成立余地 |
| **`gai`** | 蓋 | *might / perhaps* | 不確実で開かれた可能性（けだし） |
| **`gyon`** | 傾 | *tend to* | 構造的な傾き・なりやすさ |
| **`ji`** | 似 | *seem / appear to* | 投影・観測上そのように見えること |
| **`sol`** | 設 | *hypothetically / could* | 仮説として置いてみた場合の挙動 |
| **`jam`** | 潜 | *latently / on the verge of* | まだ顕在化していないが閾値直前にある状態 |

---

## 5. 前置詞と接続詞

- **所属・構成（`of`）**: **`sok`**（属）
  - 必ず **`Head sok Modifier`** の語順（英語の `A of B` かつ「AはBに属する」の漢字語順）で使います。
  - 例: `[A] sok [B]`（*A of B*）
- **空間・関係の前置詞**:
  - `nai`（内: in / within）、`o`（於: at / on）、`hyan`（向: to / toward）、`yu`（由: from / by）、`gon`（共: with）、`mu`（無: without）、`gwan`（貫: through / via）、`gan`（間: between / among）、`wol`（越: beyond / past）
- **接続詞**:
  - `wa`（和: and）、`hok`（或: or）、`ban`（反: but / however）、`yak`（若: if / given）、`in`（因: because / since）
