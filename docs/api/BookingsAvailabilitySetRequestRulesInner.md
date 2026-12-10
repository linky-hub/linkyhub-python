# BookingsAvailabilitySetRequestRulesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**day_of_week** | **int** |  | 
**start_minute** | **int** |  | 
**end_minute** | **int** |  | 
**slot_minutes** | **int** |  | 
**buffer_minutes** | **int** |  | 
**timezone** | **str** |  | 

## Example

```python
from linkyhub_api.models.bookings_availability_set_request_rules_inner import BookingsAvailabilitySetRequestRulesInner

# TODO update the JSON string below
json = "{}"
# create an instance of BookingsAvailabilitySetRequestRulesInner from a JSON string
bookings_availability_set_request_rules_inner_instance = BookingsAvailabilitySetRequestRulesInner.from_json(json)
# print the JSON string representation of the object
print(BookingsAvailabilitySetRequestRulesInner.to_json())

# convert the object into a dict
bookings_availability_set_request_rules_inner_dict = bookings_availability_set_request_rules_inner_instance.to_dict()
# create an instance of BookingsAvailabilitySetRequestRulesInner from a dict
bookings_availability_set_request_rules_inner_from_dict = BookingsAvailabilitySetRequestRulesInner.from_dict(bookings_availability_set_request_rules_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


