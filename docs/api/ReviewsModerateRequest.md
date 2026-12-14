# ReviewsModerateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | **str** |  | 

## Example

```python
from linkyhub_api.models.reviews_moderate_request import ReviewsModerateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ReviewsModerateRequest from a JSON string
reviews_moderate_request_instance = ReviewsModerateRequest.from_json(json)
# print the JSON string representation of the object
print(ReviewsModerateRequest.to_json())

# convert the object into a dict
reviews_moderate_request_dict = reviews_moderate_request_instance.to_dict()
# create an instance of ReviewsModerateRequest from a dict
reviews_moderate_request_from_dict = ReviewsModerateRequest.from_dict(reviews_moderate_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


