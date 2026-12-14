# PagesThemeRequestThemeResponsiveMobileComponentsLabels

Page chrome text: footer, toggles, lock screen, 404 (see labels.ts). Translatable.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**report** | **str** | Default: “Report” | [optional] 
**made_with** | **str** | Default: “Made with Linky Hub” | [optional] 
**footer_text** | **str** | Default: none | [optional] 
**language** | **str** | Default: “Language” | [optional] 
**pages_nav** | **str** | Default: “Pages” | [optional] 
**unpublished** | **str** | Default: “This page hasn’t been published yet.” | [optional] 
**empty_page** | **str** | Default: “This page doesn’t have any blocks yet.” | [optional] 
**dark_mode_on** | **str** | Default: “Switch to dark mode” | [optional] 
**light_mode_on** | **str** | Default: “Switch to light mode” | [optional] 
**system_mode_on** | **str** | Default: “Follow the device setting” | [optional] 
**dark_label** | **str** | Default: “Dark” | [optional] 
**light_label** | **str** | Default: “Light” | [optional] 
**color_scheme** | **str** | Default: “Dark mode” | [optional] 
**sound_on** | **str** | Default: “Turn sound on” | [optional] 
**sound_off** | **str** | Default: “Turn sound off” | [optional] 
**pause_background** | **str** | Default: “Pause background” | [optional] 
**play_background** | **str** | Default: “Play background” | [optional] 
**close** | **str** | Default: “Close” | [optional] 
**search** | **str** | Default: “Search…” | [optional] 
**copied** | **str** | Default: “Copied!” | [optional] 
**link_copied** | **str** | Default: “Link copied!” | [optional] 
**lock_wrong** | **str** | Default: “That password is not correct.” | [optional] 
**preview_checkout_off** | **str** | Default: “Checkout is off in previews.” | [optional] 
**months_short** | **str** | Default: “Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec” | [optional] 
**verified** | **str** | Default: “Verified” | [optional] 
**tags** | **str** | Default: “Tags” | [optional] 
**social_profiles** | **str** | Default: “Social profiles” | [optional] 
**jump_nav** | **str** | Default: “Jump to section” | [optional] 
**more_images** | **str** | Default: “More images” | [optional] 
**carousel_previous** | **str** | Default: “Previous” | [optional] 
**carousel_next** | **str** | Default: “Next” | [optional] 
**carousel_go_to** | **str** | Default: “Go to item {n}” | [optional] 
**view** | **str** | Default: “View” | [optional] 
**sold_out** | **str** | Default: “Sold out” | [optional] 
**password_protected** | **str** | Default: “Password protected” | [optional] 
**linked_page** | **str** | Default: “Linked page” | [optional] 
**open_in_new_tab** | **str** | Default: “Open in a new tab” | [optional] 
**lock_title** | **str** | Default: “{name} shared a private page” | [optional] 
**lock_text** | **str** | Default: “Enter the password you were given to see it.” | [optional] 
**lock_label** | **str** | Default: “Password” | [optional] 
**lock_button** | **str** | Default: “Open page” | [optional] 
**lock_checking** | **str** | Default: “Checking…” | [optional] 
**lock_note** | **str** | Default: “Whoever has this password can open the page. Only share it with people you mean to.” | [optional] 
**not_found_title** | **str** | Default: “No page here” | [optional] 
**not_found_text** | **str** | Default: “This page doesn’t exist or has been removed.” | [optional] 
**not_found_link** | **str** | Default: “Go to the home page” | [optional] 
**posts_title** | **str** | Default: “Posts” | [optional] 
**posts_back** | **str** | Default: “← {name}” | [optional] 
**posts_newer** | **str** | Default: “Newer posts” | [optional] 
**posts_older** | **str** | Default: “Older posts” | [optional] 
**posts_empty** | **str** | Default: “No posts yet.” | [optional] 
**seo_title** | **str** | Default: “{name} | Links” | [optional] 
**seo_description** | **str** | Default: “Links from {name} on Linky Hub.” | [optional] 
**coming_soon_title** | **str** | Default: “Coming soon” | [optional] 
**coming_soon_text** | **str** | Default: “Launching in” | [optional] 
**waitlist_placeholder** | **str** | Default: “Email address” | [optional] 
**waitlist_button** | **str** | Default: “Notify me” | [optional] 
**waitlist_done** | **str** | Default: “You’re on the list.” | [optional] 
**consent_text** | **str** | Default: “This page uses cookies to measure visits and ads.” | [optional] 
**consent_accept** | **str** | Default: “Accept” | [optional] 
**consent_reject** | **str** | Default: “Reject” | [optional] 
**consent_preferences** | **str** | Default: “Preferences” | [optional] 
**consent_save** | **str** | Default: “Save choices” | [optional] 
**consent_analytics** | **str** | Default: “Analytics” | [optional] 
**consent_marketing** | **str** | Default: “Marketing” | [optional] 
**consent_settings** | **str** | Default: “Cookie settings” | [optional] 
**do_not_sell** | **str** | Default: “Do not sell or share my personal information” | [optional] 
**motion_pause** | **str** | Default: “Pause motion” | [optional] 
**motion_play** | **str** | Default: “Play motion” | [optional] 
**language_suggest** | **str** | Default: “This page is also in {language}.” | [optional] 
**language_suggest_switch** | **str** | Default: “Switch” | [optional] 
**in_app_prompt** | **str** | Default: “For the best experience, open this page in your browser.” | [optional] 
**in_app_open** | **str** | Default: “Open in browser” | [optional] 
**in_app_copied** | **str** | Default: “Link copied. Paste it in your browser.” | [optional] 
**preview_banner** | **str** | Default: “Draft preview — not live yet. Links work; views, clicks, forms and checkouts aren’t recorded in previews.” | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_labels import PagesThemeRequestThemeResponsiveMobileComponentsLabels

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsLabels from a JSON string
pages_theme_request_theme_responsive_mobile_components_labels_instance = PagesThemeRequestThemeResponsiveMobileComponentsLabels.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsLabels.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_labels_dict = pages_theme_request_theme_responsive_mobile_components_labels_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsLabels from a dict
pages_theme_request_theme_responsive_mobile_components_labels_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsLabels.from_dict(pages_theme_request_theme_responsive_mobile_components_labels_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


