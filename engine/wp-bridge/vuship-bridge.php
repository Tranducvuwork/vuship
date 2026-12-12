<?php
/**
 * Plugin Name: Vuship Bridge
 * Description: Mở cho REST API (Application Password) quyền gán ngôn ngữ Polylang, nối bản dịch và ghi meta SEO RankMath. Chỉ người có quyền edit_post mới ghi được.
 * Version: 1.0.0
 * Requires PHP: 7.4
 *
 * Cài: tải file này vào wp-content/mu-plugins/ (tự kích hoạt) hoặc nén zip rồi Plugins → Add New → Upload.
 */

if (!defined('ABSPATH')) {
    exit;
}

// Thay thế ap-bridge.php cũ: nếu bản cũ đang chạy thì bản này đứng yên để tránh đăng ký trùng.
if (function_exists('ap_bridge_post_types')) {
    return;
}

function vuship_bridge_post_types() {
    $types = array_values(get_post_types(array('show_in_rest' => true, 'public' => true)));
    $types[] = 'attachment';
    $types = array_unique($types);
    return apply_filters('vuship_bridge_post_types', $types);
}

add_action('rest_api_init', function () {
    $types = vuship_bridge_post_types();

    // Meta SEO RankMath: đọc/ghi qua trường "meta" chuẩn của REST.
    foreach ($types as $type) {
        foreach (array('rank_math_title', 'rank_math_description', 'rank_math_focus_keyword') as $key) {
            register_post_meta($type, $key, array(
                'type'          => 'string',
                'single'        => true,
                'show_in_rest'  => true,
                'sanitize_callback' => 'sanitize_text_field',
                'auth_callback' => function ($allowed, $meta_key, $post_id) {
                    return current_user_can('edit_post', $post_id);
                },
            ));
        }
    }

    if (!function_exists('pll_set_post_language')) {
        register_rest_route('ap-bridge/v1', '/ping', array(
            'methods' => 'GET', 'permission_callback' => '__return_true',
            'callback' => function () { return array('ok' => true, 'polylang' => false); },
        ));
        return;
    }

    // ap_lang: ngôn ngữ của bài; ap_translations: {lang: id}
    register_rest_field($types, 'ap_lang', array(
        'get_callback' => function ($obj) {
            return pll_get_post_language($obj['id'], 'slug') ?: null;
        },
        'update_callback' => function ($value, $post) {
            if (!current_user_can('edit_post', $post->ID)) {
                return new WP_Error('ap_forbidden', 'Không có quyền sửa bài này', array('status' => 403));
            }
            if (!in_array($value, pll_languages_list(array('fields' => 'slug')), true)) {
                return new WP_Error('ap_lang', 'Ngôn ngữ không tồn tại trong Polylang: ' . $value, array('status' => 400));
            }
            pll_set_post_language($post->ID, $value);
            return true;
        },
        'schema' => array('type' => 'string', 'context' => array('view', 'edit')),
    ));
    register_rest_field($types, 'ap_translations', array(
        'get_callback' => function ($obj) {
            return function_exists('pll_get_post_translations') ? pll_get_post_translations($obj['id']) : array();
        },
        'schema' => array('type' => 'object', 'context' => array('view', 'edit')),
    ));

    register_rest_route('ap-bridge/v1', '/ping', array(
        'methods' => 'GET', 'permission_callback' => '__return_true',
        'callback' => function () {
            return array('ok' => true, 'polylang' => true, 'languages' => pll_languages_list(array('fields' => 'slug')));
        },
    ));

    register_rest_route('ap-bridge/v1', '/translations', array(
        'methods'  => 'POST',
        'permission_callback' => function () { return current_user_can('edit_posts'); },
        'args' => array('ids' => array('required' => true, 'type' => 'object')),
        'callback' => function (WP_REST_Request $req) {
            $ids = array_map('intval', (array) $req->get_param('ids'));
            $langs = pll_languages_list(array('fields' => 'slug'));
            foreach ($ids as $lang => $id) {
                if (!in_array($lang, $langs, true) || !current_user_can('edit_post', $id)) {
                    return new WP_Error('ap_bad', "Sai ngôn ngữ hoặc không có quyền: $lang=$id", array('status' => 400));
                }
                pll_set_post_language($id, $lang);
            }
            pll_save_post_translations($ids);
            return array('ok' => true, 'translations' => $ids);
        },
    ));
});
