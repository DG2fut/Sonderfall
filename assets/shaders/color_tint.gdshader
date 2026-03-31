shader_type canvas_item;

uniform vec4 tint_color : source_color = vec4(1.0, 1.0, 1.0, 1.0);
uniform float tint_strength : hint_range(0.0, 1.0) = 0.0;
uniform float saturation : hint_range(0.0, 2.0) = 1.0;

void fragment() {
	vec4 tex = texture(TEXTURE, UV);
	
	// Desaturation
	float gray = dot(tex.rgb, vec3(0.299, 0.587, 0.114));
	vec3 desaturated = mix(vec3(gray), tex.rgb, saturation);
	
	// Tint
	vec3 tinted = mix(desaturated, tint_color.rgb, tint_strength);
	
	COLOR = vec4(tinted, tex.a);
}
