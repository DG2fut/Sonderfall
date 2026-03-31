shader_type canvas_item;

uniform float vignette_intensity : hint_range(0.0, 1.0) = 0.4;
uniform float vignette_opacity : hint_range(0.0, 1.0) = 0.5;
uniform vec4 vignette_color : source_color = vec4(0.0, 0.0, 0.0, 1.0);

void fragment() {
	vec4 tex = texture(TEXTURE, UV);
	
	// Calculate vignette
	vec2 uv = UV * 2.0 - 1.0;
	float dist = length(uv);
	float vignette = smoothstep(1.0 - vignette_intensity, 1.0, dist);
	
	// Apply
	vec3 final_color = mix(tex.rgb, vignette_color.rgb, vignette * vignette_opacity);
	COLOR = vec4(final_color, tex.a);
}
