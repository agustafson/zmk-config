// Personal Miryoku Totem adjustments. Core ordering follows Miryoku.
#define MIRYOKU_CLIPBOARD_MAC
#define MIRYOKU_NAV_INVERTEDT
#define MIRYOKU_KLUDGE_DOUBLETAPBOOT

// Keep an unreachable placeholder where QWERTY was, preserving every other
// layer ID for the HUD and avoiding edits to Miryoku's generated files.
#define MIRYOKU_LAYER_LIST \
MIRYOKU_X(BASE, "Base") \
MIRYOKU_X(UNUSED, "Unused") \
MIRYOKU_X(TAP, "Tap") \
MIRYOKU_X(BUTTON, "Button") \
MIRYOKU_X(NAV, "Nav") \
MIRYOKU_X(MOUSE, "Mouse") \
MIRYOKU_X(MEDIA, "Media") \
MIRYOKU_X(NUM, "Num") \
MIRYOKU_X(SYM, "Sym") \
MIRYOKU_X(FUN, "Fun")

#define U_BASE 0
#define U_UNUSED 1
#define U_TAP 2
#define U_BUTTON 3
#define U_NAV 4
#define U_MOUSE 5
#define U_MEDIA 6
#define U_NUM 7
#define U_SYM 8
#define U_FUN 9

// 13+13 QWERTY-familiar G/H layout, with Ctrl / Option / Shift / Cmd.
#define MIRYOKU_LAYER_BASE \
&kp Q, &kp W, &kp F, &kp D, U_NA, U_NA, &kp L, &kp U, &kp Y, &kp K, \
U_MT(LCTRL,A), U_MT(LALT,R), U_MT(LSHFT,S), U_MT(LGUI,T), &kp G, &kp H, U_MT(LGUI,N), U_MT(LSHFT,E), U_MT(LALT,I), U_MT(LCTRL,O), \
U_LT(U_BUTTON,Z), U_MT(RALT,X), &kp C, &kp V, U_NA, U_NA, &kp M, &kp J, &kp P, &kp B, \
U_NP, U_NP, &magic_shift LSHFT 0, U_LT(U_NAV,BSPC), U_LT(U_MOUSE,TAB), U_LT(U_SYM,RET), U_LT(U_NUM,SPACE), U_LT(U_FUN,ESC), U_NP, U_NP

// No bindings lead here, and even direct activation cannot type QWERTY.
// The physical mapping still supplies Hyper and Meh on the outer pinkies.
#define MIRYOKU_LAYER_UNUSED \
U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, \
U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, \
U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, U_NA, \
U_NP, U_NP, U_NP, U_NP, U_NP, U_NP, U_NP, U_NP, U_NP, U_NP
#define MIRYOKU_LAYERMAPPING_UNUSED MIRYOKU_MAPPING

#define MIRYOKU_LAYER_TAP \
&kp Q, &kp W, &kp F, &kp D, U_NA, U_NA, &kp L, &kp U, &kp Y, &kp K, \
&kp A, &kp R, &kp S, &kp T, &kp G, &kp H, &kp N, &kp E, &kp I, &kp O, \
&kp Z, &kp X, &kp C, &kp V, U_NA, U_NA, &kp M, &kp J, &kp P, &kp B, \
U_NP, U_NP, &magic_shift LSHFT 0, &kp BSPC, &kp TAB, &kp RET, &kp SPACE, &kp ESC, U_NP, U_NP

// Inverted-T. Page Up/Down use the left index top and inner-home positions,
// avoiding both the excluded diagonal keys and the pinky column.
#define MIRYOKU_LAYER_NAV \
U_BOOT, &u_to_U_TAP, &kp GRAVE, &kp PG_UP, U_NA, U_NA, &kp LG(LEFT), &kp UP, &kp LG(RIGHT), &u_to_U_BASE, \
&kp LCTRL, &kp LALT, &kp LSHFT, &kp LGUI, &kp PG_DN, U_RDO, &kp LEFT, &kp DOWN, &kp RIGHT, U_NU, \
U_NA, &kp RALT, &u_to_U_NUM, &u_to_U_NAV, U_NA, U_NA, U_PST, U_CPY, U_CUT, U_UND, \
U_NP, U_NP, &trans, U_NA, U_NA, &kp RET, &kp BSPC, &kp ESC, U_NP, U_NP

// Match mouse motion and vertical scroll to the customized Nav positions.
#define MIRYOKU_LAYER_MOUSE \
U_BOOT, &u_to_U_TAP, U_NA, U_WH_U, U_NA, U_NA, U_WH_L, U_MS_U, U_WH_R, &u_to_U_BASE, \
&kp LCTRL, &kp LALT, &kp LSHFT, &kp LGUI, U_WH_D, U_RDO, U_MS_L, U_MS_D, U_MS_R, U_NU, \
U_NA, &kp RALT, &u_to_U_SYM, &u_to_U_MOUSE, U_NA, U_NA, U_PST, U_CPY, U_CUT, U_UND, \
U_NP, U_NP, &trans, U_NA, U_NA, U_BTN2, U_BTN1, U_BTN3, U_NP, U_NP

#define MIRYOKU_LAYER_MEDIA \
U_BOOT, &u_to_U_TAP, U_NA, &u_to_U_BASE, U_NA, U_RGB_TOG, U_RGB_EFF, &kp C_VOL_UP, U_RGB_HUI, U_RGB_SAI, \
&kp LCTRL, &kp LALT, &kp LSHFT, &kp LGUI, U_NA, &u_out_tog, &kp C_PREV, &kp C_VOL_DN, &kp C_NEXT, U_RGB_BRI, \
U_NA, &kp RALT, &u_to_U_FUN, &u_to_U_MEDIA, U_NA, &u_out_tog, &u_bt_sel_0, &u_bt_sel_1, &u_bt_sel_2, &u_bt_sel_3, \
U_NP, U_NP, &trans, U_NA, U_NA, &kp C_STOP, &kp C_PP, &kp C_MUTE, U_NP, U_NP

#define MIRYOKU_LAYER_NUM \
&numpad_plus, &kp N7, &kp N8, &kp N9, U_NA, U_NA, &u_to_U_BASE, U_NA, &u_to_U_TAP, U_BOOT, \
&numpad_minus, &kp N4, &kp N5, &kp N6, &kp EQUAL, U_NA, &kp LGUI, &kp LSHFT, &kp LALT, &kp LCTRL, \
&numpad_divide, &kp N1, &kp N2, &kp N3, U_NA, U_NA, &u_to_U_NUM, &u_to_U_NAV, &kp RALT, U_NA, \
U_NP, U_NP, &trans, &kp N0, &numpad_decimal, U_NA, U_NA, U_NA, U_NP, U_NP

#define MIRYOKU_LAYER_SYM \
&kp LBKT, &kp RBKT, &kp LPAR, &kp RPAR, U_NA, U_NA, &kp EXCL, &kp AT, &kp HASH, &kp DLLR, \
&kp COMMA, &kp DOT, &kp SLASH, &kp SEMI, &kp BSLH, &kp PRCNT, &kp LGUI, &kp LSHFT, &kp LALT, &kp LCTRL, \
&kp SQT, &kp MINUS, &kp EQUAL, &kp GRAVE, U_NA, U_NA, &kp CARET, &kp AMPS, &kp ASTRK, &kp PLUS, \
U_NP, U_NP, &trans, U_NA, U_NA, U_NA, U_NA, U_NA, U_NP, U_NP

#define MIRYOKU_LAYER_FUN \
&kp F12, &kp F7, &kp F8, &kp F9, U_NA, U_NA, &u_to_U_BASE, U_NA, &u_to_U_TAP, U_BOOT, \
&kp F11, &kp F4, &kp F5, &kp F6, &direct_fence, U_NA, &kp LGUI, &kp LSHFT, &kp LALT, &kp LCTRL, \
&kp F10, &kp F1, &kp F2, &kp F3, U_NA, U_NA, &kp C_VOL_DN, &kp C_MUTE, &kp C_VOL_UP, &u_to_U_MEDIA, \
U_NP, U_NP, &trans, &kp SPACE, &kp TAB, U_NA, U_NA, U_NA, U_NP, U_NP

#define MIRYOKU_LAYER_BUTTON \
U_UND, U_CUT, U_CPY, U_PST, U_RDO, U_RDO, U_PST, U_CPY, U_CUT, U_UND, \
&kp LCTRL, &kp LALT, &kp LSHFT, &kp LGUI, U_NU, U_NU, &kp LGUI, &kp LSHFT, &kp LALT, &kp LCTRL, \
U_UND, U_CUT, U_CPY, U_PST, U_RDO, U_RDO, U_PST, U_CPY, U_CUT, U_UND, \
U_NP, U_NP, &trans, U_BTN1, U_BTN2, U_BTN2, U_BTN1, U_BTN3, U_NP, U_NP

// Preserve the Totem's two extra pinky switches as immediate Hyper and Meh.
#define MIRYOKU_LAYOUTMAPPING_TOTEM(K00,K01,K02,K03,K04,K05,K06,K07,K08,K09,K10,K11,K12,K13,K14,K15,K16,K17,K18,K19,K20,K21,K22,K23,K24,K25,K26,K27,K28,K29,N30,N31,K32,K33,K34,K35,K36,K37,N38,N39) \
K00 K01 K02 K03 &none &none K06 K07 K08 K09 \
K10 K11 K12 K13 K14 K15 K16 K17 K18 K19 \
&kp LC(LA(LS(LGUI))) K20 K21 K22 K23 &none &none K26 K27 K28 K29 &kp LC(LA(LSHFT)) \
K32 K33 K34 K35 K36 K37
